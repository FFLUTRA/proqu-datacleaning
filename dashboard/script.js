
async function loadDashboard() {
    try {
        // Load all project data
        const [cleanResponse, rejectedResponse, qualityResponse] =
            await Promise.all([
                fetch("../data/clean_orders.csv"),
                fetch("../data/rejected_orders.csv"),
                fetch("../data/quality_summary.json")
            ]);

        if (!cleanResponse.ok || !rejectedResponse.ok || !qualityResponse.ok) {
            throw new Error("Could not load project data.");
        }

        const cleanText = await cleanResponse.text();
        const rejectedText = await rejectedResponse.text();
        const quality = await qualityResponse.json();

        // Parse CSV data, including values containing commas
        function parseCSV(text) {
            const lines = text.trim().split(/\r?\n/);

            return lines.slice(1)
                .filter(line => line.trim() !== "")
                .map(line => {
                    const values = [];
                    let value = "";
                    let insideQuotes = false;

                    for (let i = 0; i < line.length; i++) {
                        const char = line[i];

                        if (char === '"') {
                            if (insideQuotes && line[i + 1] === '"') {
                                value += '"';
                                i++;
                            } else {
                                insideQuotes = !insideQuotes;
                            }
                        } else if (char === "," && !insideQuotes) {
                            values.push(value);
                            value = "";
                        } else {
                            value += char;
                        }
                    }

                    values.push(value);
                    return values;
                });
        }

        // Convert clean CSV rows into objects
        const orders = parseCSV(cleanText).map(row => ({
            order_id: row[0],
            order_date: row[1],
            customer_name: row[2],
            amount: Number(row[3])
        }));

        // Convert rejected CSV rows into objects
        const rejectedOrders = parseCSV(rejectedText).map(row => ({
            order_id: row[0],
            order_date: row[1],
            customer_name: row[2],
            amount: row[3],
            rejection_reason: row[4]
        }));

        // --------------------------------
        // MAIN STATISTICS
        // --------------------------------

        document.getElementById("totalOrders").textContent =
            orders.length;

        const customers = [...new Set(
            orders.map(order => order.customer_name)
        )];

        document.getElementById("totalCustomers").textContent =
            customers.length;

        const totalRevenue = orders.reduce(
            (total, order) => total + order.amount,
            0
        );

        document.getElementById("totalRevenue").textContent =
            "€" + totalRevenue.toLocaleString("en-US", {
                minimumFractionDigits: 0,
                maximumFractionDigits: 2
            });

        // --------------------------------
        // DATA QUALITY SUMMARY
        // --------------------------------

        document.getElementById("acceptedOrders").textContent =
            quality.accepted_orders;

        document.getElementById("rejectedOrders").textContent =
            quality.rejected_orders;

        document.getElementById("duplicateOrders").textContent =
            quality.duplicate_orders;

        document.getElementById("invalidDates").textContent =
            quality.invalid_dates;

        document.getElementById("invalidAmounts").textContent =
            quality.invalid_amounts;

        document.getElementById("totalRecords").textContent =
            quality.total_records;

        // --------------------------------
        // MONTHLY REVENUE
        // --------------------------------

        const monthlyRevenue = {};

        orders.forEach(order => {
            const month = order.order_date.slice(0, 7);

            if (!monthlyRevenue[month]) {
                monthlyRevenue[month] = 0;
            }

            monthlyRevenue[month] += order.amount;
        });

        const monthlyContainer =
            document.getElementById("monthlyRevenue");

        monthlyContainer.innerHTML = "";

        const maxRevenue = Math.max(
            ...Object.values(monthlyRevenue),
            1
        );

        Object.entries(monthlyRevenue)
            .sort(([a], [b]) => a.localeCompare(b))
            .forEach(([month, revenue]) => {
                const percentage = (revenue / maxRevenue) * 100;

                monthlyContainer.innerHTML += `
                    <div class="revenue-item">
                        <div class="revenue-info">
                            <span>${month}</span>
                            <strong>€${revenue.toFixed(2)}</strong>
                        </div>

                        <div class="progress">
                            <div class="progress-bar"
                                style="width: ${percentage}%">
                            </div>
                        </div>
                    </div>
                `;
            });

        // --------------------------------
        // TOP 5 CUSTOMERS
        // --------------------------------

        const customerTotals = {};

        orders.forEach(order => {
            const customer = order.customer_name;

            if (!customerTotals[customer]) {
                customerTotals[customer] = 0;
            }

            customerTotals[customer] += order.amount;
        });

        const topCustomers = Object.entries(customerTotals)
            .sort((a, b) => b[1] - a[1])
            .slice(0, 5);

        const customersContainer =
            document.getElementById("topCustomers");

        customersContainer.innerHTML = "";

        topCustomers.forEach(([name, total], index) => {
            customersContainer.innerHTML += `
                <div class="customer-item">
                    <span>${index + 1}. ${name}</span>
                    <strong>€${total.toFixed(2)}</strong>
                </div>
            `;
        });

        // --------------------------------
        // CLEAN ORDERS TABLE
        // --------------------------------

        const searchInput = document.getElementById("searchInput");
        const tableBody = document.getElementById("ordersTable");
        const previousBtn = document.getElementById("previousBtn");
        const nextBtn = document.getElementById("nextBtn");
        const pageInfo = document.getElementById("pageInfo");
        const resultsCount = document.getElementById("resultsCount");

        const rowsPerPage = 10;
        let currentPage = 1;
        let filteredOrders = [...orders];

        function displayOrders() {
            const totalPages = Math.max(
                1,
                Math.ceil(filteredOrders.length / rowsPerPage)
            );

            if (currentPage > totalPages) {
                currentPage = totalPages;
            }

            const start = (currentPage - 1) * rowsPerPage;

            const pageOrders = filteredOrders.slice(
                start,
                start + rowsPerPage
            );

            tableBody.innerHTML = "";

            if (pageOrders.length === 0) {
                tableBody.innerHTML = `
                    <tr>
                        <td colspan="4">No orders found.</td>
                    </tr>
                `;
            } else {
                pageOrders.forEach(order => {
                    tableBody.innerHTML += `
                        <tr>
                            <td>${order.order_id}</td>
                            <td>${order.order_date}</td>
                            <td>${order.customer_name}</td>
                            <td>€${order.amount.toFixed(2)}</td>
                        </tr>
                    `;
                });
            }

            pageInfo.textContent =
                `Page ${currentPage} of ${totalPages}`;

            resultsCount.textContent =
                `${filteredOrders.length} orders found`;

            previousBtn.disabled = currentPage === 1;
            nextBtn.disabled = currentPage === totalPages;
        }

        // Search orders
        searchInput.addEventListener("input", () => {
            const searchTerm = searchInput.value.toLowerCase().trim();

            filteredOrders = orders.filter(order =>
                order.order_id.toLowerCase().includes(searchTerm) ||
                order.customer_name.toLowerCase().includes(searchTerm)
            );

            currentPage = 1;
            displayOrders();
        });

        // Previous page
        previousBtn.addEventListener("click", () => {
            if (currentPage > 1) {
                currentPage--;
                displayOrders();
            }
        });

        // Next page
        nextBtn.addEventListener("click", () => {
            const totalPages = Math.ceil(
                filteredOrders.length / rowsPerPage
            );

            if (currentPage < totalPages) {
                currentPage++;
                displayOrders();
            }
        });

        displayOrders();

        // --------------------------------
        // REJECTED ORDERS REPORT
        // --------------------------------

        const rejectedTable =
            document.getElementById("rejectedTable");

        const rejectedCountLabel =
            document.getElementById("rejectedCountLabel");

        rejectedCountLabel.textContent =
            `${rejectedOrders.length} rejected`;

        rejectedTable.innerHTML = "";

        if (rejectedOrders.length === 0) {
            rejectedTable.innerHTML = `
                <tr>
                    <td colspan="5">No rejected orders.</td>
                </tr>
            `;
        } else {
            rejectedOrders.forEach(order => {
                rejectedTable.innerHTML += `
                    <tr>
                        <td>${order.order_id}</td>
                        <td>${order.order_date}</td>
                        <td>${order.customer_name}</td>
                        <td>${order.amount || "—"}</td>
                        <td>${order.rejection_reason}</td>
                    </tr>
                `;
            });
        }

        console.log("Dashboard loaded successfully!");

    } catch (error) {
        console.error("Dashboard error:", error);

        document.getElementById("ordersTable").innerHTML = `
            <tr>
                <td colspan="4">
                    Could not load orders. Please use Live Server.
                </td>
            </tr>
        `;
    }
}

loadDashboard();

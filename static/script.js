let sentimentChart, salesChart, profitChart;

document.getElementById("uploadForm").addEventListener("submit", async (e) => {
    e.preventDefault();

    const formData = new FormData();
    formData.append("file", document.getElementById("file").files[0]);

    const res = await fetch("/analyze", {
        method: "POST",
        body: formData
    });

    const data = await res.json();

    renderSentimentChart(data.sentiment_stats);
    renderBusinessCharts(data.graph_data);
    renderMetrics(data.business_metrics);
    renderSummary(data.review_summary);
    renderInsights(data.business_insights);
});

function renderSentimentChart(stats) {
    const ctx = document.getElementById("sentimentChart");
    if (sentimentChart) sentimentChart.destroy();

    sentimentChart = new Chart(ctx, {
        type: "pie",
        data: {
            labels: ["Positive", "Neutral", "Negative"],
            datasets: [{
                data: [
                    stats.Positive,
                    stats.Neutral,
                    stats.Negative
                ]
            }]
        }
    });
}

function renderBusinessCharts(graph) {

    if (salesChart) salesChart.destroy();
    salesChart = new Chart(document.getElementById("salesReturnsChart"), {
        type: "bar",
        data: {
            labels: graph.sales.map((_, i) => `Item ${i+1}`),
            datasets: [
                { label: "Sales", data: graph.sales },
                { label: "Returns", data: graph.returns }
            ]
        }
    });

    if (profitChart) profitChart.destroy();
    profitChart = new Chart(document.getElementById("profitChart"), {
        type: "line",
        data: {
            labels: graph.profit.map((_, i) => `Item ${i+1}`),
            datasets: [
                { label: "Profit", data: graph.profit, tension: 0.3 }
            ]
        }
    });
}

function renderMetrics(metrics) {
    document.getElementById("revenue").innerText = metrics.total_revenue;
    document.getElementById("profit").innerText = metrics.total_profit;
    document.getElementById("roi").innerText = metrics.roi;
    document.getElementById("returns").innerText = metrics.total_returns;
}

function renderSummary(summary) {
    document.getElementById("overallSummary").innerText = summary.overall;

    fillList("likes", summary.likes);
    fillList("dislikes", summary.dislikes);
}

function renderInsights(insights) {
    fillList("businessInsights", insights);
}

function fillList(id, items) {
    const ul = document.getElementById(id);
    ul.innerHTML = "";
    items.forEach(text => {
        const li = document.createElement("li");
        li.textContent = text;
        ul.appendChild(li);
    });
}

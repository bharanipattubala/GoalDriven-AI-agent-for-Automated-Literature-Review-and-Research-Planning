function analyze() {
    const topic = document.getElementById("topic").value.trim();
    if (!topic) {
        alert("Enter research topic");
        return;
    }

    fetch("/analyze", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({topic})
    })
    .then(res => res.json())
    .then(data => {

        let articlesHTML = data.articles.map(a =>
            `<li><a href="${a.pdf}" target="_blank">${a.title}</a></li>`
        ).join("");

        let planHTML = data.plan.map(p => `<li>${p}</li>`).join("");

        let datasetHTML = data.datasets.map(d => `<li>${d}</li>`).join("");

        document.getElementById("output").innerHTML = `
            <h2>Research Topic</h2>
            <p>${data.topic}</p>

            <h2>Relevant Research Papers</h2>
            <ul>${articlesHTML}</ul>

            <h2>Chapter-wise Summary</h2>
            <pre>${data.summary}</pre>

            <h2>Research Plan</h2>
            <ul>${planHTML}</ul>

            <h2>Datasets Identified</h2>
            <ul>${datasetHTML}</ul>

            <h2>Audio Summary</h2>
            <audio controls src="${data.audio}"></audio>

            <br><br>
            <a href="/download/ieee">Download IEEE Format</a> | <br><br>
            <a href="/download/college">Download College Format</a>
        `;
    });
}

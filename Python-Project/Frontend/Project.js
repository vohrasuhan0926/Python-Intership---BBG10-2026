let img = null;
let pdfUrl = null;

// Screenshot Capture
document.getElementById("capturebtn").onclick = async function() {
    const [tab] = await chrome.tabs.query({active: true, currentWindow: true});

    img = await chrome.tabs.captureVisibleTab(tab.windowId, {format: "png"});

    document.getElementById("preview").src = img;
    document.getElementById("preview").style.display = "block";
    document.getElementById("emptyPreview").style.display = "none";

    document.getElementById("pdfbtn").disabled = false;
    document.getElementById("cancelbtn").disabled = false;
    document.getElementById("retrybtn").disabled = false;

    document.getElementById("message").textContent = "Screenshot Captured!";
};

// Retry Screenshot
document.getElementById("retrybtn").onclick = function() {
    document.getElementById("capturebtn").click();
};

// Cancel Screenshot
document.getElementById("cancelbtn").onclick = function() {
    img = null;

    document.getElementById("preview").src = "";
    document.getElementById("preview").style.display = "none";
    document.getElementById("emptyPreview").style.display = "block";

    document.getElementById("pdfbtn").disabled = true;
    document.getElementById("downloadBtn").disabled = true;

    document.getElementById("message").textContent = "Cancelled!";
};

// Convert Screenshot to PDF
document.getElementById("pdfbtn").onclick = async function() {
    if (!img) return;

    document.getElementById("message").textContent = "Converting PDF...";

    try {
        const response = await fetch("http://127.0.0.1:5000/create-pdf", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({
                image: img,
                page_size: document.getElementById("pageSize").value,
                orientation: document.getElementById("orientation").value,
                fit: document.getElementById("fit").value
            })
        });

        if (!response.ok) throw new Error("PDF Failed!");

        const pdf = await response.blob();

        if (pdfUrl) URL.revokeObjectURL(pdfUrl);

        pdfUrl = URL.createObjectURL(pdf);

        document.getElementById("pdfPreview").src = pdfUrl;
        document.getElementById("pdfPreview").style.display = "block";

        document.getElementById("downloadBtn").disabled = false;
        document.getElementById("message").textContent = "PDF Ready!";

    } catch (error) {
        document.getElementById("message").textContent = error.message;
    }
};

// Download PDF
document.getElementById("downloadBtn").onclick = function() {
    if (!pdfUrl) return;

    chrome.downloads.download({
        url: pdfUrl,
        filename: "Website-Screenshot.pdf",
        saveAs: true
    });
};
let pdfFile = null;
let preview =
document.getElementById("preview")
let message =
document.getElementById("message")

let screenshot;

document.getElementById("capturebtn")
.onclick = async function() {
    let canvas = await
html2canvas(document.body);
    screenshot = canvas.toDataURL();
    preview.src = screenshot;
    message.innerHTML = "Screenshot Captured!";
};
document.getElementById("cancelbtn")
.onclick = function() {
    preview.src = " ";
    screenshot = null;
    message.innerHTML = "Cancelled!";
};
document.getElementById("retrybtn")
.onclick = function() {
document.getElementById("capturebtn")
.click();
};
let pdfBlob = null;

document.getElementById("convertBtn").onclick = async function() {
    try {
        if (!screenshot) {
            message.innerHTML = "Capture Screenshot First!";
            return;
        }

        message.innerHTML = "Converting PDF...";

        let imageBlob = await fetch(screenshot).then(r => r.blob());

        let formData = new FormData();
        formData.append("image", imageBlob, "screenshot.png");

        let response = await fetch("http://127.0.0.1:5000/convert", {
            method: "POST",
            body: formData
        });

        if (!response.ok) {
            throw new Error("PDF conversion failed");
        }

        pdfBlob = await response.blob();

        message.innerHTML = "PDF Ready!";
    }
    catch (error) {
        message.innerHTML = "Error: " + error.message;
        console.log(error);
    }
};

document.getElementById("downloadBtn").onclick = function() {
    if (!pdfBlob) {
        message.innerHTML = "First Convert to PDF!";
        return;
    }

    let link = document.createElement("a");
    link.href = URL.createObjectURL(pdfBlob);
    link.download = "Website.pdf";
    link.click();

    message.innerHTML = "PDF Downloaded!";
};
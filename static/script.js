function fillSpam() {
    document.querySelector('input[name="subject"]').value = "Congratulations! Claim Your Free Prize";
    document.querySelector('textarea[name="message"]').value =
        "You are selected as a lucky winner! Click now to claim your free cash reward urgently.";
    updateCounts();
}

function fillHam() {
    document.querySelector('input[name="subject"]').value = "Project Meeting Tomorrow";
    document.querySelector('textarea[name="message"]').value =
        "Hi team, we have our project discussion tomorrow at 10 AM in the lab. Please be on time.";
    updateCounts();
}

function clearForm() {
    document.querySelector('input[name="subject"]').value = "";
    document.querySelector('textarea[name="message"]').value = "";
    document.getElementById("charCount").innerText = "Characters: 0";
    document.getElementById("wordCount").innerText = "Words: 0";
}

function updateCounts() {
    let text = document.getElementById("messageBox").value;
    let charCount = text.length;
    let wordCount = text.trim() === "" ? 0 : text.trim().split(/\s+/).length;

    document.getElementById("charCount").innerText = "Characters: " + charCount;
    document.getElementById("wordCount").innerText = "Words: " + wordCount;
}
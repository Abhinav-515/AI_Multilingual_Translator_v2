async function translateText() {

    const text = document.getElementById("inputText").value;

    const response = await fetch("/translate", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            text: text
        })
    });

    const data = await response.json();

    document.getElementById("detectedLanguage").innerText =
        data.source_language;

    document.getElementById("english").innerText =
        data.english;

    document.getElementById("hindi").innerText =
        data.hindi;

    document.getElementById("telugu").innerText =
        data.telugu;

    document.getElementById("odia").innerText =
        data.odia;
}
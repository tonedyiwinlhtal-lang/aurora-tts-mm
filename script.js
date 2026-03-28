const generateBtn = document.getElementById('generateBtn');
const speedSlider = document.getElementById('speedSlider');
const speedVal = document.getElementById('speedVal');

speedSlider.oninput = () => speedVal.innerText = `${speedSlider.value}%`;

generateBtn.onclick = async () => {
    const text = document.getElementById('textInput').value;
    if (!text) return alert("စာသားထည့်ပါ");

    generateBtn.innerText = "Processing...";
    generateBtn.disabled = true;

    try {
        const response = await fetch('/api/generate-tts', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                text: text,
                voice: document.getElementById('voiceSelect').value,
                speed: parseInt(speedSlider.value),
                filename: "Aurora_Audio"
            })
        });

        const data = await response.json();
        if (data.filename) {
            const audioPath = `/api/download-audio/${data.filename}`;
            document.getElementById('audioPlayer').src = audioPath;
            document.getElementById('downloadBtn').href = audioPath;
            document.getElementById('resultArea').style.display = 'block';
        }
    } catch (err) {
        alert("Error occurred!");
    } finally {
        generateBtn.innerHTML = '<i class="fas fa-magic"></i> Generate Audio';
        generateBtn.disabled = false;
    }
};

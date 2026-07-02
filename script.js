const imageInput = document.getElementById("imageInput");
const analyzeBtn = document.getElementById("analyzeBtn");

const originalImage = document.getElementById("originalImage");
const resultImage = document.getElementById("resultImage");

const lane1 = document.getElementById("lane1");
const lane2 = document.getElementById("lane2");
const lane3 = document.getElementById("lane3");
const lane4 = document.getElementById("lane4");

const totalImages = document.getElementById("totalImages");
const totalVehicles = document.getElementById("totalVehicles");
const averageVehicles = document.getElementById("averageVehicles");
const highestTraffic = document.getElementById("highestTraffic");

const historyTable = document.getElementById("historyTable");

const API = "http://127.0.0.1:8000";


// ========================
// Upload + Predict
// ========================

analyzeBtn.addEventListener("click", async () => {

    if (imageInput.files.length === 0) {
        alert("Please select an image.");
        return;
    }

    const file = imageInput.files[0];

    // Original Image
    originalImage.src = URL.createObjectURL(file);

    const formData = new FormData();
    formData.append("file", file);

    analyzeBtn.innerText = "Analyzing...";
    analyzeBtn.disabled = true;

    try {

        const response = await fetch(`${API}/predict`, {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        // Detected Image
        resultImage.src = `${API}/download-image?time=` + new Date().getTime();

        updateLane(lane1, data.lanes["Lane 1"]);
        updateLane(lane2, data.lanes["Lane 2"]);
        updateLane(lane3, data.lanes["Lane 3"]);
        updateLane(lane4, data.lanes["Lane 4"]);

        loadStatistics();
        loadHistory();

    } catch (error) {

        console.log(error);
        alert("Backend not running!");

    }

    analyzeBtn.innerText = "Analyze Traffic";
    analyzeBtn.disabled = false;

});


// ========================
// Lane Update
// ========================

function updateLane(card, lane) {

    card.innerHTML = `
        <h3>${card.id.toUpperCase()}</h3>

        <p><b>Vehicles :</b> ${lane.vehicles}</p>

        <p><b>Traffic :</b> ${lane.traffic_level}</p>

        <p><b>Green Signal :</b> ${lane.signal_time} sec</p>
    `;

}


// ========================
// Statistics
// ========================

async function loadStatistics() {

    try {

        const response = await fetch(`${API}/statistics`);

        const data = await response.json();

        totalImages.innerText = data.total_images;
        totalVehicles.innerText = data.total_vehicles;
        averageVehicles.innerText = data.average_vehicles;
        highestTraffic.innerText = data.max_vehicles;

    } catch (error) {

        console.log(error);

    }

}


// ========================
// History
// ========================

async function loadHistory() {

    try {

        const response = await fetch(`${API}/history`);

        const data = await response.json();

        historyTable.innerHTML = "";

        if (data.history.length === 0) {

            historyTable.innerHTML = `
                <tr>
                    <td colspan="3">No History Available</td>
                </tr>
            `;

            return;
        }

        data.history.forEach(item => {

            historyTable.innerHTML += `
                <tr>
                    <td>${item.id}</td>
                    <td>${item.image_name}</td>
                    <td>${item.total_vehicles}</td>
                </tr>
            `;

        });

    } catch (error) {

        console.log(error);

    }

}


// ========================
// Initial Load
// ========================

loadStatistics();
loadHistory();
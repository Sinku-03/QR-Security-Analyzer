const startButton =
    document.getElementById("start-camera");

const stopButton =
    document.getElementById("stop-camera");

const cameraSection =
    document.getElementById("camera-section");

const scanStatus =
    document.getElementById("scan-status");


let html5QrCode = null;

let scannerRunning = false;


// -----------------------------------------
// START CAMERA
// -----------------------------------------

async function startCamera() {

    try {

        cameraSection.style.display = "block";

        scanStatus.textContent =
            "Starting camera...";


        html5QrCode =
            new Html5Qrcode("qr-reader");


        await html5QrCode.start(

            {
                facingMode: "environment"
            },

            {
                fps: 10,

                qrbox: {
                    width: 250,
                    height: 250
                }
            },

            qrCodeMessage => {

                handleQRCode(qrCodeMessage);

            },

            errorMessage => {

                // Ignore normal scanning errors.
                // Scanner continuously searches for QR codes.

            }

        );


        scannerRunning = true;

        scanStatus.textContent =
            "Camera active. Point it at a QR code.";


    } catch (error) {

        console.error(error);

        scanStatus.textContent =
            "Unable to start camera. Check camera permission.";

    }

}


// -----------------------------------------
// QR CODE FOUND
// -----------------------------------------

async function handleQRCode(content) {

    if (!scannerRunning) {
        return;
    }


    scannerRunning = false;


    scanStatus.textContent =
        "QR detected. Analyzing...";


    await stopCamera();


    await sendQRToServer(content);

}


// -----------------------------------------
// STOP CAMERA
// -----------------------------------------

async function stopCamera() {

    if (html5QrCode) {

        try {

            if (html5QrCode.isScanning) {

                await html5QrCode.stop();

            }

            html5QrCode.clear();

        } catch (error) {

            console.error(error);

        }

    }


    html5QrCode = null;

    scannerRunning = false;

}


// -----------------------------------------
// SEND QR CONTENT TO FLASK
// -----------------------------------------

async function sendQRToServer(content) {

    try {

        const response =
            await fetch("/analyze-content", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    content: content
                })

            });


        const data =
            await response.json();


        if (!response.ok) {

            scanStatus.textContent =
                data.error || "Analysis failed.";

            return;

        }


        sessionStorage.setItem(
            "scanResult",
            JSON.stringify(data)
        );


        window.location.href =
            "/camera-result";


    } catch (error) {

        console.error(error);

        scanStatus.textContent =
            "Could not send QR data to the server.";

    }

}


// -----------------------------------------
// BUTTON EVENTS
// -----------------------------------------

startButton.addEventListener(
    "click",
    startCamera
);


stopButton.addEventListener(
    "click",
    async function () {

        await stopCamera();

        cameraSection.style.display =
            "none";

        scanStatus.textContent =
            "Camera stopped.";

    }
);
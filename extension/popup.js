
document.getElementById("scan")
    .addEventListener("click", async () => {
        const result = document.getElementById("result");

        try {
            const [tab] = await chrome.tabs.query({
                active: true,
                currentWindow: true
            });

            const response = await chrome.tabs.sendMessage(
                tab.id,
                { action: "scan" }
            );

            const { total, suspicious, high } = response;
            if (![total, suspicious, high].every(Number.isInteger)) {
                throw new Error("Refresh the webpage to load the current extension.");
            }
            result.textContent = total + " links detected · " +
                suspicious + " suspicious · " + high + " high risk (mock)";
        } catch (error) {
            result.textContent =
                "Open or refresh a supported webpage.";
        }
    });

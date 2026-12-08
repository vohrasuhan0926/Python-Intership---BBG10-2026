chrome.action.onClicked.addListener((tab) => {

    chrome.tabs.captureVisibleTab(
        tab.windowId,
        { format: "png" },
        (screenshot) => {

            if (chrome.runtime.lastError) {
                console.log(chrome.runtime.lastError.message);
                return;
            }

            chrome.tabs.sendMessage(tab.id, {
                action: "capture",
                screenshot: screenshot
            });
        }
    );

});
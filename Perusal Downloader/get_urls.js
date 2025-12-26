/* * Improved Perusall Scraper
 * 1. Scrolls incrementally to trigger lazy loading for ALL pages.
 * 2. Collects URLs once scrolling hits the bottom.
 */

var scrollInterval = setInterval(() => {
    // Scroll down by 500px or the window height
    window.scrollBy(0, window.innerHeight);

    // Check if we have hit the bottom of the page
    if ((window.innerHeight + window.scrollY) >= document.body.offsetHeight) {
        
        // Give it a moment to ensure final renders, then extract
        clearInterval(scrollInterval);
        
        setTimeout(() => {
            var imgs = document.querySelectorAll("img.chunk");
            var urls = [];
            imgs.forEach((e) => urls.push(e.src));
            
            // Clean title extraction
            var spl = location.pathname.split('/');
            var docTitle = spl[spl.length-1] || "perusall_doc";

            console.info('Copy everything below this line for data.py:');
            console.info('---------------------------------------------');
            console.info('title = "' + docTitle + '"');
            console.info('urls = """');
            console.info(urls.join('\n'));
            console.info('"""');
        }, 2000); // Wait 2 seconds after hitting bottom to grab URLs
    }
}, 1000); // Scroll every 1 second
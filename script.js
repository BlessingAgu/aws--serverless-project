const apiUrl = "https://nlbvlepzxh.execute-api.us-east-2.amazonaws.com/visitors";
async function updateVisitorCount(){

    const response = await fetch(apiUrl, {
        method:  "POST"

    });

    const data = await response.json();

    document.getElementById("visitor-count").textContent =
       data.visitor_count;
}
 updateVisitorCount();
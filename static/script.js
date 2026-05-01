function loadDocument() {
    const selectedUser = document.getElementById("userSelect").value;
    const selectedDocument = document.getElementById("documentSelect").value;
    const container = document.getElementById("documents");

    fetch(`/documents/${selectedDocument}`, {
        headers: {
            "User-Id": selectedUser
        }
    })
    .then(response => {
        if (!response.ok) {
            return response.text().then(err => {
                container.innerText = err;
                throw new Error("Request failed");
            });
        }
        return response.json();
    })
    .then(data => {
        container.innerText = JSON.stringify(data, null, 2);
        document.getElementById("contentInput").value = data.content;
    })
    .catch(error => {
        console.log(error);
    });
}

function updateDocument() {
    const selectedUser = document.getElementById("userSelect").value;
    const selectedDocument = document.getElementById("documentSelect").value;
    const newContent = document.getElementById("contentInput").value;
    const container = document.getElementById("documents");

    fetch(`/documents/${selectedDocument}`, {
        method: "PUT",
        headers: {
            "Content-Type": "application/json",
            "User-Id": selectedUser
        },
        body: JSON.stringify({
            content: newContent
        })
    })
    .then(response => {
        if (!response.ok) {
            return response.text().then(err => {
                container.innerText = err;
                throw new Error("Update failed");
            });
        }
        return response.json();
    })
    .then(data => {
        container.innerText = JSON.stringify(data, null, 2);
    })
    .catch(error => {
        console.log(error);
    });
}
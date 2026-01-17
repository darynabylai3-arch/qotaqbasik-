const form = document.getElementById("form");
const result = document.getElementById("result");
const caloriesText = document.getElementById("calories");

form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const data = {
        weight: Number(document.getElementById("weight").value),
        height: Number(document.getElementById("height").value),
        age: Number(document.getElementById("age").value),
        gender: document.getElementById("gender").value
    };

    const response = await fetch("/tasks/", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    });

    const resultData = await response.json();
    caloriesText.innerText = Math.round(resultData.calories);
    result.classList.remove("hidden");
});

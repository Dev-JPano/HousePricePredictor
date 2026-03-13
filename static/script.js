const toggle = document.getElementById("themeToggle")

// Load saved theme
const savedTheme = localStorage.getItem("theme")

if (savedTheme === "light") {
    document.body.classList.add("light")
    toggle.innerText = "☀️"
} else {
    toggle.innerText = "🌙"
}


// Toggle theme
toggle.addEventListener("click", () => {

    document.body.classList.toggle("light")

    if (document.body.classList.contains("light")) {
        toggle.innerText = "☀️"
        localStorage.setItem("theme", "light")
    } else {
        toggle.innerText = "🌙"
        localStorage.setItem("theme", "dark")
    }

})

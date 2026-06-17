document.addEventListener("DOMContentLoaded", () => {
    const pawBtn = document.getElementById("paw-refresh-btn");
    const illustration = document.getElementById("weather-illustration");
    const badge = document.getElementById("weather-badge-icon");
    const tempVal = document.getElementById("temp-value");
    const weatherDesc = document.getElementById("weather-desc");
    const feelsLikeVal = document.getElementById("feels-like-val");
    const humidityVal = document.getElementById("humidity-val");
    const windVal = document.getElementById("wind-val");
    const dateTimeEl = document.getElementById("current-date-time");
    const wisdomQuote = document.getElementById("wisdom-quote");
    const wisdomAuthor = document.getElementById("wisdom-author");

    // Format current date and time
    function updateTimestamp() {
        const options = { 
            weekday: 'long', 
            month: 'short', 
            day: 'numeric', 
            hour: '2-digit', 
            minute: '2-digit'
        };
        const now = new Date();
        dateTimeEl.textContent = now.toLocaleDateString('en-US', options);
    }

    // Map weather images to body classes for dynamic themes
    function updateTheme(imageName) {
        // Reset all classes
        document.body.className = "";
        
        if (imageName.includes("sunny")) {
            document.body.classList.add("weather-clear-day");
        } else if (imageName.includes("night")) {
            document.body.classList.add("weather-clear-night");
        } else if (imageName.includes("cloudy")) {
            document.body.classList.add("weather-cloudy");
        } else if (imageName.includes("rainy")) {
            document.body.classList.add("weather-rainy");
        } else if (imageName.includes("snowy")) {
            document.body.classList.add("weather-snowy");
        } else {
            document.body.classList.add("weather-clear-day");
        }
    }

    // Fetch weather details from Flask backend API
    async function fetchWeather(silent = false) {
        if (!silent) {
            illustration.classList.add("loading");
        }
        
        try {
            const response = await fetch("/api/weather");
            if (!response.ok) {
                throw new Error("Network response was not ok");
            }
            const data = await response.json();
            
            if (data.error) {
                throw new Error(data.error);
            }

            // Update UI elements with retrieved data
            tempVal.textContent = Math.round(data.temperature);
            weatherDesc.textContent = data.description;
            feelsLikeVal.textContent = `${Math.round(data.feels_like)}°C`;
            humidityVal.textContent = `${data.humidity}%`;
            windVal.textContent = `${data.wind_speed} km/h`;
            badge.textContent = data.icon;
            
            // Image transition
            if (!silent) {
                const tempImg = new Image();
                tempImg.src = data.image;
                tempImg.onload = () => {
                    illustration.src = data.image;
                    illustration.classList.remove("loading");
                    updateTheme(data.image);
                };
            } else {
                illustration.src = data.image;
                updateTheme(data.image);
            }

            updateTimestamp();
        } catch (error) {
            console.error("Error fetching weather:", error);
            weatherDesc.textContent = "Error loading weather data";
            illustration.classList.remove("loading");
        }
    }

    // Fetch random wisdom advice from Flask API
    async function fetchAdvice() {
        pawBtn.classList.add("loading");
        
        try {
            const response = await fetch("/api/advice");
            if (!response.ok) {
                throw new Error("Failed to fetch advice");
            }
            const data = await response.json();
            
            // Fade out
            wisdomQuote.style.opacity = 0;
            wisdomAuthor.style.opacity = 0;
            
            // Update and Fade in
            setTimeout(() => {
                wisdomQuote.textContent = `"${data.advice}"`;
                wisdomAuthor.textContent = `— ${data.author}`;
                wisdomQuote.style.opacity = 1;
                wisdomAuthor.style.opacity = 1;
            }, 250);
        } catch (error) {
            console.error("Error fetching advice:", error);
            wisdomQuote.textContent = '"Time spent with cats is never wasted."';
            wisdomAuthor.textContent = "— Sigmund Freud";
            wisdomQuote.style.opacity = 1;
            wisdomAuthor.style.opacity = 1;
        } finally {
            setTimeout(() => {
                pawBtn.classList.remove("loading");
            }, 800);
        }
    }

    // Add click event listener to the cat paw button for wisdom advice
    pawBtn.addEventListener("click", () => {
        pawBtn.style.transform = "scale(0.9)";
        setTimeout(() => {
            pawBtn.style.transform = "";
            fetchAdvice();
        }, 100);
    });

    // Initial load
    fetchWeather(false);
    fetchAdvice();

    // Auto-refresh weather every 10 minutes (10 * 60 * 1000 ms)
    setInterval(() => {
        fetchWeather(true);
    }, 10 * 60 * 1000);
});

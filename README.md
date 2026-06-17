# Paris Weather Cat 🐾

A beautiful, premium weather application featuring a cozy Paris-and-cat motif. It fetches real-time weather information from Open-Meteo for Paris and renders it with custom illustrations and an interactive cat-paw refresh button.

## Architecture & File Structure

The project has the following structure:
- [app.py](file:///Users/margo/Documents/code_projects/agy-cli-projects/testproject/app.py) - Flask Python backend that calls the free Open-Meteo API and maps weather codes.
- [templates/index.html](file:///Users/margo/Documents/code_projects/agy-cli-projects/testproject/templates/index.html) - Vanilla HTML5 template featuring semantic structure, SEO metadata, and Google Fonts (`Outfit` & `Comfortaa`).
- [static/css/style.css](file:///Users/margo/Documents/code_projects/agy-cli-projects/testproject/static/css/style.css) - Vanilla CSS3 stylesheet implementing a modern dark mode, glassmorphism panels, dynamic weather-based background gradients, and smooth animation keyframes.
- [static/js/app.js](file:///Users/margo/Documents/code_projects/agy-cli-projects/testproject/static/js/app.js) - JavaScript module coordinating API requests, page loading states, time updates, and theme swaps.
- [static/images/](file:///Users/margo/Documents/code_projects/agy-cli-projects/testproject/static/images) - Directory containing the generated custom weather illustrations:
  - [sunny.jpg](file:///Users/margo/Documents/code_projects/agy-cli-projects/testproject/static/images/sunny.jpg)
  - [cloudy.jpg](file:///Users/margo/Documents/code_projects/agy-cli-projects/testproject/static/images/cloudy.jpg)
  - [rainy.jpg](file:///Users/margo/Documents/code_projects/agy-cli-projects/testproject/static/images/rainy.jpg)
  - [snowy.jpg](file:///Users/margo/Documents/code_projects/agy-cli-projects/testproject/static/images/snowy.jpg)
  - [night.jpg](file:///Users/margo/Documents/code_projects/agy-cli-projects/testproject/static/images/night.jpg)

## Premium Design Features

1. **Cat Paw Refresh Button**: A custom-designed SVG cat paw button that:
   - Wiggles playfully when hovered over.
   - Rotates continuously during loading.
   - Triggers a scale-down "press" effect when clicked.
2. **Glassmorphism Panels**: Semi-transparent frosted-glass styling for cards, allowing the dynamic backdrop gradients to show through.
3. **Dynamic Weather Themes**: Background colors smoothly transition depending on whether the current weather in Paris is sunny, cloudy, rainy, snowy, or if it is currently night time.
4. **Vapor/Glow Badges**: Float-animated badge overlays displaying current weather condition emojis.

## Setup & Running the Application

1. Create a virtual environment:
   ```bash
   python3 -m venv .venv
   ```
2. Activate the virtual environment:
   - On macOS/Linux:
     ```bash
     source .venv/bin/activate
     ```
   - On Windows:
     ```bash
     .venv\Scripts\activate
     ```
3. Install the dependencies:
   ```bash
   pip install flask requests
   ```
4. Start the application:
   ```bash
   python app.py
   ```
5. Open your browser and navigate to `http://127.0.0.1:5001`.


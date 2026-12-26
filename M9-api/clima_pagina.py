
import tkinter as tk
from tkinter import messagebox
import requests
import datetime
import threading
import re
from urllib.parse import quote



# CONFIGURATION


root = tk.Tk()
root.title("Weather Application")
root.geometry("500x820")
root.configure(bg="white")
root.resizable(False, False)

API_URL = "https://wttr.in"

# Fonts
TITLE_FONT = ("Helvetica", 20, "bold")
NORMAL_FONT = ("Helvetica", 12)
TEMP_FONT = ("Helvetica", 65, "bold")
ASCII_FONT = ("Courier New", 10)



# DATE AND TIME


date_label = tk.Label(
    root,
    text="",
    bg="white",
    font=("Helvetica", 14, "bold")
)
date_label.pack(pady=(15, 0))

time_label = tk.Label(
    root,
    text="",
    bg="white",
    font=("Helvetica", 12)
)
time_label.pack()


def update_clock():
    now = datetime.datetime.now()

    date_label.config(
        text=now.strftime("%A, %d %B %Y")
    )

    time_label.config(
        text=now.strftime("%I:%M:%S %p")
    )

    root.after(1000, update_clock)


update_clock()



# CITY SEARCH


search_frame = tk.Frame(root, bg="white")
search_frame.pack(pady=20)

city_entry = tk.Entry(
    search_frame,
    width=25,
    font=("Helvetica", 13)
)
city_entry.pack(side="left", ipady=7, padx=5)



# LOCATION


location_label = tk.Label(
    root,
    text="Search for a city",
    bg="white",
    font=TITLE_FONT
)
location_label.pack()

country_label = tk.Label(
    root,
    text="",
    bg="white",
    font=NORMAL_FONT
)
country_label.pack(pady=3)



# ASCII WEATHER ART


ascii_frame = tk.Frame(root, bg="white")
ascii_frame.pack(pady=10)

ascii_weather = tk.Text(
    ascii_frame,
    width=100,
    height=10,
    bg="white",
    fg="black",
    font=ASCII_FONT,
    borderwidth=0,
    highlightthickness=0,
    wrap="none",
    padx=5,
    pady=5
)

ascii_weather.pack()

ascii_weather.tag_configure(
    "center",
    justify="center"
)


# ANSI COLOR PALETTE

ANSI_COLORS = {
    30: "#000000",
    31: "#CD3131",
    32: "#0DBC79",
    33: "#E5E510",
    34: "#2472C8",
    35: "#BC3FBC",
    36: "#11A8CD",
    37: "#E5E5E5",

    90: "#666666",
    91: "#F14C4C",
    92: "#23D18B",
    93: "#F5F543",
    94: "#3B8EEA",
    95: "#D670D6",
    96: "#29B8DB",
    97: "#FFFFFF"
}

DEFAULT_COLOR = "#2472C8"


def configure_ascii_tags():

    for code, color in ANSI_COLORS.items():

        ascii_weather.tag_configure(
            f"ansi_{code}",
            foreground=color,
            justify="center"
        )

    ascii_weather.tag_configure(
        "default",
        foreground=DEFAULT_COLOR,
        justify="center"
    )


configure_ascii_tags()



# ANSI PARSER


ANSI_PATTERN = re.compile(r"\x1b\[([0-9;]*)m")


def display_colored_ascii(art, description=""):

    ascii_weather.config(state="normal")
    ascii_weather.delete("1.0", tk.END)

    # Remove terminal control sequences
    art = art.replace("\r", "")

    # Center the ASCII art
    lines = art.strip("\n").split("\n")

    max_width = max(
        (len(line) for line in lines),
        default=0
    )

    # Same width in every line: centering them one by one would
    # deform the drawing
    art = "\n".join(line.ljust(max_width) for line in lines)

    # Parse ANSI colors
    current_color = "default"
    position = 0

    for match in ANSI_PATTERN.finditer(art):

        # Insert text before ANSI sequence
        text_part = art[position:match.start()]

        if text_part:
            ascii_weather.insert(
                tk.END,
                text_part,
                (current_color,)
            )

        codes = match.group(1)

        if codes == "":
            codes = "0"

        for code in codes.split(";"):

            try:
                code = int(code)
            except ValueError:
                continue

            if code == 0:
                current_color = "default"

            elif code in ANSI_COLORS:
                current_color = f"ansi_{code}"

        position = match.end()

    # Insert remaining text
    remaining = art[position:]

    if remaining:
        ascii_weather.insert(
            tk.END,
            remaining,
            (current_color,)
        )

    # If wttr.in didn't provide ANSI colors,
    # apply a weather-specific color.

    content = ascii_weather.get("1.0", tk.END)

    if "\x1b[" not in art:

        description = description.lower()

        if any(word in description for word in
               ["sun", "clear"]):
            color = "#E5A000"

        elif any(word in description for word in
                 ["rain", "drizzle", "shower"]):
            color = "#2472C8"

        elif any(word in description for word in
                 ["snow", "sleet"]):
            color = "#56A6D8"

        elif any(word in description for word in
                 ["thunder", "storm"]):
            color = "#9146C8"

        else:
            color = "#64748B"

        ascii_weather.tag_configure(
            "default",
            foreground=color,
            justify="center"
        )

    # Apply centered alignment to every line
    ascii_weather.tag_add(
        "center",
        "1.0",
        tk.END
    )

    ascii_weather.config(state="disabled")



# TEMPERATURE


temperature_label = tk.Label(
    root,
    text="--°C",
    bg="white",
    font=TEMP_FONT
)
temperature_label.pack(pady=5)


description_label = tk.Label(
    root,
    text="",
    bg="white",
    font=("Helvetica", 14)
)
description_label.pack()



# WEATHER DETAILS


details_frame = tk.Frame(root, bg="white")
details_frame.pack(pady=20)

humidity_label = tk.Label(
    details_frame,
    text="Humidity: --",
    bg="white",
    font=NORMAL_FONT
)
humidity_label.grid(row=0, column=0, padx=20, pady=8)

feels_label = tk.Label(
    details_frame,
    text="Feels like: --°C",
    bg="white",
    font=NORMAL_FONT
)
feels_label.grid(row=0, column=1, padx=20, pady=8)

max_label = tk.Label(
    details_frame,
    text="Max: --°C",
    bg="white",
    font=NORMAL_FONT
)
max_label.grid(row=1, column=0, padx=20, pady=8)

min_label = tk.Label(
    details_frame,
    text="Min: --°C",
    bg="white",
    font=NORMAL_FONT
)
min_label.grid(row=1, column=1, padx=20, pady=8)

wind_label = tk.Label(
    details_frame,
    text="Wind: --",
    bg="white",
    font=NORMAL_FONT
)
wind_label.grid(row=2, column=0, padx=20, pady=8)

visibility_label = tk.Label(
    details_frame,
    text="Visibility: --",
    bg="white",
    font=NORMAL_FONT
)
visibility_label.grid(row=2, column=1, padx=20, pady=8)



# COORDINATES


coordinates_label = tk.Label(
    root,
    text="Coordinates: --",
    bg="white",
    font=("Helvetica", 10)
)
coordinates_label.pack(pady=5)



# LOADING STATUS


status_label = tk.Label(
    root,
    text="",
    bg="white",
    fg="gray",
    font=("Helvetica", 10)
)
status_label.pack()



# WEATHER API


def get_weather():

    city = city_entry.get().strip()

    if not city:
        messagebox.showwarning(
            "Missing city",
            "Please enter a city name."
        )
        return

    search_button.config(state="disabled")
    status_label.config(text="Loading weather data...")

    threading.Thread(
        target=fetch_weather,
        args=(city,),
        daemon=True
    ).start()


def fetch_weather(city):

    try:

        # Request JSON from wttr.in

        response = requests.get(
            f"{API_URL}/{quote(city)}",
            params={
                "format": "j1"
            },
            headers={
                "User-Agent": "Mozilla/5.0"
            },
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        # Current conditions

        current = data["current_condition"][0]

        # Location information

        area = data["nearest_area"][0]

        city_name = area["areaName"][0]["value"]
        country = area["country"][0]["value"]

        latitude = area["latitude"]
        longitude = area["longitude"]

        # Temperature

        temperature = current["temp_C"]
        feels_like = current["FeelsLikeC"]

        humidity = current["humidity"]

        # Weather description

        description = current["weatherDesc"][0]["value"]

        # Wind

        wind_speed = current["windspeedKmph"]
        wind_direction = current["winddir16Point"]

        # Visibility

        visibility = current["visibility"]

        # Today's maximum and minimum

        today = data["weather"][0]

        maximum = today["maxtempC"]
        minimum = today["mintempC"]

        # Get colored ASCII weather art

        ascii_response = requests.get(
            f"{API_URL}/{quote(city)}",
            params={
                "0": "",
                "T": ""
            },
            headers={
                "User-Agent": "curl/8.0"
            },
            timeout=15
        )

        ascii_response.raise_for_status()

        ascii_art = ascii_response.text

        # Send data to Tkinter main thread

        root.after(
            0,
            lambda: update_interface(
                city_name,
                country,
                latitude,
                longitude,
                temperature,
                feels_like,
                humidity,
                description,
                maximum,
                minimum,
                wind_speed,
                wind_direction,
                visibility,
                ascii_art
            )
        )

    except requests.exceptions.RequestException as error:

        # The text is built here because Python deletes `error`
        # before the main thread runs show_error
        root.after(0, show_error, f"Connection error:\n{error}")

    except (KeyError, IndexError, ValueError) as error:

        root.after(
            0,
            show_error,
            f"Could not process weather data:\n{error}"
        )



# UPDATE INTERFACE


def update_interface(
    city,
    country,
    latitude,
    longitude,
    temperature,
    feels_like,
    humidity,
    description,
    maximum,
    minimum,
    wind_speed,
    wind_direction,
    visibility,
    ascii_art
):

    location_label.config(text=city)
    country_label.config(text=country)

    temperature_label.config(
        text=f"{temperature}°C"
    )

    description_label.config(
        text=description
    )

    humidity_label.config(
        text=f"Humidity: {humidity}%"
    )

    feels_label.config(
        text=f"Feels like: {feels_like}°C"
    )

    max_label.config(
        text=f"Max: {maximum}°C"
    )

    min_label.config(
        text=f"Min: {minimum}°C"
    )

    wind_label.config(
        text=f"Wind: {wind_speed} km/h {wind_direction}"
    )

    visibility_label.config(
        text=f"Visibility: {visibility} km"
    )

    coordinates_label.config(
        text=f"Coordinates: {latitude}, {longitude}"
    )

    # Display colored ASCII art

    display_colored_ascii(
        ascii_art,
        description
    )

    status_label.config(
        text="Weather data updated successfully."
    )

    search_button.config(state="normal")



# ERROR HANDLING


def show_error(error):

    status_label.config(
        text="Unable to retrieve weather data."
    )

    search_button.config(state="normal")

    messagebox.showerror(
        "Weather Error",
        error
    )



# SEARCH BUTTON


search_button = tk.Button(
    search_frame,
    text="Search",
    font=("Helvetica", 11, "bold"),
    command=get_weather,
    bg="#222222",
    fg="white",
    padx=12,
    pady=5
)

search_button.pack(side="left", padx=5)


city_entry.bind(
    "<Return>",
    lambda event: get_weather()
)



# FOOTER


footer = tk.Label(
    root,
    text="Weather data provided by wttr.in",
    bg="white",
    fg="gray",
    font=("Helvetica", 9)
)

footer.pack(side="bottom", pady=12)



# START APPLICATION


root.mainloop()

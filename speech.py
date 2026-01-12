"""
------------------------------------------------------------
 Script Name:        Song_Search_Lyrics_YouTube.py

 Description:        This script allows the user to search for
                     a song by speaking its name. It performs
                     three main functions:
                     1. Uses speech recognition to capture the
                        song name from the microphone.
                     2. Searches for the song's lyrics on AZLyrics
                        and saves them to a text file.
                     3. Searches for the song on YouTube and plays
                        the first video result.

 Author:             Razmik Bazeyan
 Created On:         30.12.2025
 Last Modified:      04.01.2026

 Version:            1.0
 Python Version:     3.x

 Usage:
     python Song_Search_Lyrics_YouTube.py

 Dependencies:
     - selenium
     - speech_recognition
     - time
     - webdriver for Edge (or compatible browser)

 Notes:
     - Requires a working microphone for speech input.
     - Make sure the Edge WebDriver is installed and in PATH.
     - The lyrics are saved in "lyrics.txt" in the script directory.
     - The script automatically opens a browser to search and play the song.
------------------------------------------------------------
"""



from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import speech_recognition as sr
import time


def recognize_song():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Say a song name...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio, language="en-US").lower()
        print("Searching for:", text)
        return text
    except sr.UnknownValueError:
        print("Could not understand")
        return None


def get_lyrics(song_name):
    driver = webdriver.Edge()
    driver.get("https://www.azlyrics.com/")

    search_box = driver.find_element(By.CLASS_NAME, "form-control")
    search_box.send_keys(song_name)
    search_box.send_keys(Keys.ENTER)

    time.sleep(5)

    td_element = driver.find_elements(By.CLASS_NAME, "text-left.visitedlyr")[0]
    link_element = td_element.find_element(By.TAG_NAME, "a")
    link_element.click()

    time.sleep(5)

    el = driver.find_element(By.CLASS_NAME, "col-xs-12.col-lg-8.text-center")
    lyrics = el.text

    with open("lyrics.txt", "w", encoding="utf-8") as f:
        f.write(lyrics)

    driver.quit()
    print("Lyrics saved to lyrics.txt")


def play_on_youtube(song_name):
    driver = webdriver.Edge()
    driver.get("https://www.youtube.com")

    search_box = driver.find_element(By.NAME, "search_query")
    search_box.send_keys(song_name)
    search_box.send_keys(Keys.ENTER)

    time.sleep(2)

    videos = driver.find_elements(By.ID, "video-title")
    videos[0].click()

    time.sleep(30)
    driver.quit()


def main():
    song = recognize_song()
    if song:
        get_lyrics(song)
        play_on_youtube(song)


if __name__ == "__main__":
    main()

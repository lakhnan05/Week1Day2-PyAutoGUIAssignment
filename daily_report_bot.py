import pyautogui
import re
import time
import tkinter as tk
from datetime import datetime

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5

current_price = None


URL = "https://www.screener.in/company/TMCV/consolidated/"

def openChrome():
    print("Open Chrome")
    time.sleep(2)
    pyautogui.hotkey("win", "r")
    time.sleep(1)
    pyautogui.typewrite("chrome\n", interval=0.1)
    time.sleep(2)

def navigateToScreener():
    print("Open new tab and navigate to Screener")
    pyautogui.hotkey("ctrl", "t")
    pyautogui.typewrite(URL + "\n", interval=0.1)
    time.sleep(5)

def extactCurrentPrice():
    pyautogui.hotkey("ctrl", "a")
    pyautogui.hotkey("ctrl", "c")
    time.sleep(1)

    clipboard = tk.Tk()
    clipboard.withdraw()
    try:
        page_text = clipboard.clipboard_get()
    finally:
        clipboard.destroy()

    match = re.search(
        r"Current Price\s*₹?\s*([\d,]+(?:\.\d+)?)",
        page_text,
    )
    if not match:
        raise ValueError("Could not find Current Price in the copied webpage text.")

    current_price = match.group(1)
    return current_price

def openExcel():
    print("Open Excel")
    time.sleep(2)
    pyautogui.hotkey("win", "r")
    time.sleep(1)
    pyautogui.typewrite("excel\n", interval=0.1)
    time.sleep(5)
    pyautogui.press("enter")

def formatExcel():
    pyautogui.hotkey("ctrl", "home")
    pyautogui.hotkey("ctrl", "shift", "right")
    pyautogui.press("alt")
    pyautogui.press("h")
    pyautogui.press("o")
    pyautogui.press("w")
    pyautogui.write("25")
    pyautogui.press("enter")

def saveExcel():
    filename = f"daily_report_{datetime.now().strftime('%Y-%m-%d')}.xlsx"
    pyautogui.press("f12")
    time.sleep(2)
    pyautogui.hotkey("ctrl", "a")
    pyautogui.write(filename, interval=0.05)
    pyautogui.press("enter")
    time.sleep(2)

def takeScreenshot ():
    print("Take Screenshot")
    time.sleep(2)
    pyautogui.screenshot().save("screenshot.png")

def addCurrentPriceToExcel(price):
    print("Add Current Price to Excel")
    pyautogui.typewrite("Stock", interval=0.1)
    pyautogui.press("tab")
    pyautogui.typewrite("Current Price", interval=0.1)
    pyautogui.press("tab")
    pyautogui.typewrite("Date & Time", interval=0.1)
    pyautogui.press("tab")
    pyautogui.typewrite("Comments", interval=0.1)
    pyautogui.press("enter")
    pyautogui.press("home")
    pyautogui.typewrite("TATA MOTOR", interval=0.1)
    pyautogui.press("tab")
    pyautogui.write(price, interval=0.1)
    pyautogui.press("tab")
    pyautogui.typewrite("=Now()", interval=0.1)
    pyautogui.press("tab")
    if(int(price) < 500):
        pyautogui.typewrite("BUY", interval=0.1)
    else:
        pyautogui.typewrite("DON'T BUY", interval=0.1)
    pyautogui.press("enter")
    formatExcel()



def main():
    print("Step 1: Open Chrome")
    time.sleep(2)
    openChrome()
    print("Step 2: Navigate to Screener")
    navigateToScreener()
    time.sleep(5)
    print("Step 3: Extract Current Price")
    current_price = extactCurrentPrice()

    print("Step 4: Open Excel")
    openExcel()

    print("Step 5: Add Current Price to Excel")
    addCurrentPriceToExcel(current_price)
    print("Step 6: Take Screenshot")
    takeScreenshot()
    print("Step 7: Save Excel report")
    saveExcel()

if __name__ == "__main__":
    main()

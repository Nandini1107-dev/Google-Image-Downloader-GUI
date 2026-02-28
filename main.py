import os
import time
import urllib.request
import threading
from tkinter import *
from tkinter import messagebox
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


def download_images(keyword, num_images):
    folder_name = keyword
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)

    driver.get("https://www.google.com/search?tbm=isch&q=" + keyword)
    time.sleep(3)

    for _ in range(5):
        driver.find_element(By.TAG_NAME, "body").send_keys(Keys.END)
        time.sleep(2)

    images = driver.find_elements(By.TAG_NAME, "img")

    count = 0
    for i, img in enumerate(images):
        if count >= num_images:
            break
        try:
            src = img.get_attribute("src")
            if src and "http" in src:
                file_path = os.path.join(folder_name, f"{count}.jpg")
                urllib.request.urlretrieve(src, file_path)
                count += 1
        except:
            pass

    driver.quit()


def start_download():
    keyword = keyword_entry.get()
    number = number_entry.get()

    if keyword == "" or number == "":
        messagebox.showerror("Error", "Please fill all fields")
        return

    try:
        number = int(number)
    except:
        messagebox.showerror("Error", "Enter valid number")
        return

    status_label.config(text="Downloading... Please wait")
    threading.Thread(target=run_download, args=(keyword, number)).start()


def run_download(keyword, number):
    download_images(keyword, number)
    status_label.config(text="Download Completed")
    messagebox.showinfo("Success", "Images Downloaded Successfully!")


# GUI Design
root = Tk()
root.title("Google Image Downloader")
root.geometry("400x300")
root.resizable(False, False)

Label(root, text="Google Image Downloader", font=("Arial", 16, "bold")).pack(pady=10)

Label(root, text="Enter Keyword:").pack()
keyword_entry = Entry(root, width=30)
keyword_entry.pack(pady=5)

Label(root, text="Number of Images:").pack()
number_entry = Entry(root, width=30)
number_entry.pack(pady=5)

Button(root, text="Download Images", command=start_download, bg="green", fg="white").pack(pady=20)

status_label = Label(root, text="")
status_label.pack()

root.mainloop()
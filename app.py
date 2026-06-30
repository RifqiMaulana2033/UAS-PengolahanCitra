import os
from glob import glob

from image_processing import *
import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ===============================
# Window
# ===============================

app = ctk.CTk()

app.title("Pengolahan Citra Digital")

app.geometry("1280x720")

# ===============================
# Load Dataset
# ===============================

files = sorted(glob("dataset/*.jpg"))

current = 0

# ===============================
# Sidebar
# ===============================

sidebar = ctk.CTkFrame(app,width=250)

sidebar.pack(side="left",fill="y",padx=10,pady=10)

title = ctk.CTkLabel(
    sidebar,
    text="DATASET",
    font=("Arial",22,"bold")
)

title.pack(pady=10)

listbox = ctk.CTkScrollableFrame(
    sidebar,
    width=220,
    height=600
)

listbox.pack(pady=10)

buttons=[]

for i,file in enumerate(files):

    name=os.path.basename(file)

    def choose(index=i):

        global current

        current=index

        load_current_image()

    btn=ctk.CTkButton(

        listbox,

        text=name,

        width=200,

        command=choose

    )

    btn.pack(pady=3)

    buttons.append(btn)

main = ctk.CTkFrame(app)

main.pack(
    side="left",
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

filename = ctk.CTkLabel(

    main,

    text="Tidak ada gambar",

    font=("Arial",22,"bold")

)

filename.pack(pady=15)

grid = ctk.CTkFrame(main)

grid.pack(
    fill="both",
    expand=True,
    pady=(0,10)
)

labels=[]

images=[]     # penting!

titles=[

"Original",

"Gray",

"Binary",

"Histogram",

"Brightness",

"Mean",

"Median",

"Gaussian",

"Sobel",

"Canny",

"Threshold"

]

for i,title in enumerate(titles):

    frame=ctk.CTkFrame(

        grid,

        width=250,

        height=170

    )

    frame.grid(

        row=i//4,

        column=i%4,

        padx=10,

        pady=10

    )

    lbl1=ctk.CTkLabel(

        frame,

        text=title,

        font=("Arial",16,"bold")

    )

    lbl1.pack(pady=8)

    lbl2=ctk.CTkLabel(

        frame,

        text="Belum ada gambar"

    )

    lbl2.pack(expand=True)

    labels.append(lbl2)

    images.append(None)

bottom=ctk.CTkFrame(main)

bottom.pack(
    fill="x",
    pady=(5,5)
)

def previous_image():

    global current

    if current>0:

        current-=1

        load_current_image()

prev=ctk.CTkButton(

    bottom,

    text="<< Previous",

    command=previous_image

)

prev.pack(

side="left",

padx=20,

pady=15

)

def next_image():

    global current

    if current < len(files)-1:

        current += 1

        load_current_image()

next = ctk.CTkButton(

    bottom,

    text="Next >>",

    command=next_image

)

next.pack(

side="right",

padx=20,

pady=15

)

status=ctk.CTkLabel(

main,

text=f"{len(files)} Images Loaded"

)

status.pack(pady=5)

import cv2
from PIL import Image

def load_current_image():

    global current

    if len(files)==0:
        return

    file=files[current]

    filename.configure(
        text=os.path.basename(file)
    )

    img=cv2.imread(file)

    gray=grayscale(img)

    binary_img=binary(gray)

    hist=histogram_equalization(gray)

    bright=brightness(img)

    mean=mean_filter(img)

    median=median_filter(img)

    gaussian=gaussian_filter(img)

    sob=sobel(gray)

    can=canny(gray)

    th = threshold(gray)

    images_cv = [

        cv2.cvtColor(img, cv2.COLOR_BGR2RGB),

        gray,

        binary_img,

        hist,

        cv2.cvtColor(bright, cv2.COLOR_BGR2RGB),

        cv2.cvtColor(mean, cv2.COLOR_BGR2RGB),

        cv2.cvtColor(median, cv2.COLOR_BGR2RGB),

        cv2.cvtColor(gaussian, cv2.COLOR_BGR2RGB),

        sob,

        can,

        th

    ]

    
    for i, image in enumerate(images_cv):

        if len(image.shape) == 2:
            pil = Image.fromarray(image)
        else:
            pil = Image.fromarray(image)

        pil.thumbnail((220,140))

        photo = ctk.CTkImage(
            light_image=pil,
            dark_image=pil,
            size=(220,140)
        )

        images[i] = photo

        labels[i].configure(
            image=photo,
            text=""
        )

    status.configure(
        text=f"{current+1}/{len(files)} Images"
    )

load_current_image()

app.mainloop()
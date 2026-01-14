from tkinter import ttk
import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk


WIDTH = 350
HEIGHT = 400

original_img = None
edited_img = None

#to display image on canvas
def display_img_on_canvas(img, canvas):
    canvas.delete("all")

    img = Image.fromarray(img)
    img.thumbnail((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
    img = ImageTk.PhotoImage(img)

    canvas.image = img 
    canvas.create_image(
    canvas.winfo_width()//2,
    canvas.winfo_height()//2,
    anchor="center",
    image=img
)


# upload image
def upload_image():
    global original_img, edited_img

    file_path = filedialog.askopenfilename()
    if  file_path:

     img = cv2.imread(file_path)
     img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
#stores images for processing 
    original_img = img.copy()
    edited_img = img.copy()
#showing images on canvas
    display_img_on_canvas(original_img, original_canvas)
    display_img_on_canvas(edited_img, edited_canvas)

# image filters
def grayscale():
    global edited_img
    gray = cv2.cvtColor(original_img, cv2.COLOR_RGB2GRAY)
    edited_img = cv2.cvtColor(gray, cv2.COLOR_GRAY2RGB)
    display_img_on_canvas(edited_img, edited_canvas)

def blur():
    global edited_img
    edited_img = cv2.GaussianBlur(original_img, (5, 5), 0)
    display_img_on_canvas(edited_img, edited_canvas)

def sharpen():
    global edited_img
    kernel = np.array([[0, -1, 0],
                       [-1, 5, -1],
                       [0, -1, 0]])
    edited_img = cv2.filter2D(original_img, -1, kernel)
    display_img_on_canvas(edited_img, edited_canvas)

def edge_detection():
    global edited_img
    gray = cv2.cvtColor(original_img, cv2.COLOR_RGB2GRAY)
    edges = cv2.Canny(gray, 100, 200)
    edited_img = cv2.cvtColor(edges, cv2.COLOR_GRAY2RGB)
    display_img_on_canvas(edited_img, edited_canvas)

def increase_brightness():
    global edited_img
    brightness = np.ones(edited_img.shape, dtype="uint8") * 50
    edited_img = cv2.add(edited_img, brightness)
    display_img_on_canvas(edited_img, edited_canvas)

def decrease_brightness():
    global edited_img
    brightness = np.ones(edited_img.shape, dtype="uint8") * 50
    edited_img = cv2.subtract(edited_img, brightness)
    display_img_on_canvas(edited_img, edited_canvas)


# saving edited image
def save_edited_image(img):
    if img is None:
        print("No image to save! Upload an image first.")
        return
    # convert img to PIL if it’s a numpy array
    from PIL import Image
    Image.fromarray(img.astype('uint8')).save("edited_img.png")
    print("Image saved! You can now upload it to Drive manually.")



# create main window
window = tk.Tk()
window.title("Photo Editor")
window.geometry("850x580+300+110")

# App icon
icon_img = Image.open("icon.jpg")
icon = ImageTk.PhotoImage(icon_img)
window.iconphoto(False, icon)

# creates left frame for buttons
left_frame = ttk.Frame(window, width=250, height=560)
left_frame.pack(side="left", fill="y")

ttk.Button(left_frame, text="Upload Image", command=upload_image).pack(pady=5)
ttk.Button(left_frame, text="Grayscale", command=grayscale).pack(pady=5)
ttk.Button(left_frame, text="Blur", command=blur).pack(pady=5)
ttk.Button(left_frame, text="Sharpen", command=sharpen).pack(pady=5)
ttk.Button(left_frame, text="Edge Detection", command=edge_detection).pack(pady=5)
ttk.Button(left_frame, text="Increase Brightness", command=increase_brightness).pack(pady=5)
ttk.Button(left_frame, text="Decrease Brightness", command=decrease_brightness).pack(pady=5)
ttk.Button(left_frame, text="Save Image",command=lambda: save_edited_image(edited_img)).pack(pady=5)

# creates canvas for image display 
right_canvas = tk.Frame(window, bg="gray")
right_canvas.pack(side="right", fill="both", expand=True)

original_canvas = tk.Canvas(right_canvas, width=WIDTH, height=HEIGHT, bg="white")
original_canvas.pack(side="left", padx=10, pady=10)

edited_canvas = tk.Canvas(right_canvas, width=WIDTH, height=HEIGHT, bg="white")
edited_canvas.pack(side="left", padx=10, pady=10)

# run window
window.mainloop()

from PIL import Image
from io import BytesIO
import requests 

import customtkinter as ctk 

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.geometry("800x700")
        self.resizable(False,False)
        self.title("Online Image Viewer")

        app_main_label = ctk.CTkLabel(
            self,
            text="Online Image Viewer",
            font=("",24,"bold"),
        )
        app_main_label.place(x=400,y=50,anchor="center")

        app_sec_label = ctk.CTkLabel(
            self,
            text="In-Memory Image Viewer",
            font=("",12,"bold"),
        )
        app_sec_label.place(x=400,y=80,anchor="center")

        self.url_entry = ctk.CTkEntry(
            self,
            width=180,
            placeholder_text="Enter URL"
        )
        self.url_entry.place(x=400,y=120,anchor="center")

        show_button = ctk.CTkButton(
            self, 
            width=30,
            text="Show",
            command=self.show_result
        )
        show_button.place(x=500,y=107)

        self.result_frame = ctk.CTkFrame(
            self,
            width=700,
            height=450,
        )
        self.result_frame.place(x=400,y=400,anchor="center")

    def show_image(self,image):
        self.clean_frame()
        ctk_image = ctk.CTkImage(image,size=(600,400))
        self.image_lable = ctk.CTkLabel(
            self.result_frame,
            text="",
            image=ctk_image
        )
        self.image_lable.place(x=350,y=225,anchor="center")
    def clean_frame(self):
        for child in self.result_frame.winfo_children():
            child.destroy()
    def show_error(self,error_msg):
        self.clean_frame()
        error_labal = ctk.CTkLabel(
            self.result_frame,
            text=f"Error : {error_msg}",
            font=("",24,"bold"),
            text_color="red"
        )
        error_labal.place(x=350,y=225,anchor="center")

    def show_result(self):
        url = self.url_entry.get()

        if url : 
            try: 
                image_bytes = requests.get(url,headers={"User-Agent": "Mozilla/5.0"})
                try : 
                    image = Image.open(BytesIO(image_bytes.content))
                    if image : 
                        self.show_image(image)
                except : 
                    self.show_error("Error In Respose Format")
            except requests.exceptions.RequestException as e : 
                self.show_error("Error While Get Image")
        else:
            self.show_error("Enter A URL")


if __name__ == '__main__':
    app = App()
    app.mainloop()
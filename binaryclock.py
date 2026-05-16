import tkinter as tk
from datetime import datetime

def get_time():
    now=datetime.now()
    h=now.hour
    m=now.minute
    s=now.second
    return (h,m,s)

def get_binary_time():
    (h,m,s)=get_time()
    h_digits=[int(d) for d in str(h)]
    m_digits=[int(d) for d in str(m)]
    s_digits=[int(d) for d in str(s)]
    print(h_digits, m_digits, s_digits)

root=tk.Tk()

#Create frame to contain binary labels for hours, minutes, seconds
binary_frame=tk.Frame(root)
binary_frame.pack()
get_binary_time() #Just for testing the function. Delete or comment out when not needed

#Create binary labels for hours
h_10=tk.Label(binary_frame)
h_20=tk.Label(binary_frame)
h_tens=[h_20, h_10]
h_01=tk.Label(binary_frame)
h_02=tk.Label(binary_frame)
h_04=tk.Label(binary_frame)
h_08=tk.Label(binary_frame)
h_ones=[h_08, h_04, h_02, h_01]

root.mainloop()
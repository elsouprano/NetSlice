import tkinter as tk
from tkinter import messagebox
from logic import get_subnet_details 

def on_calculate():
    user_data = entry.get()
    results = get_subnet_details(user_data)
    
    if results:
        output_text.config(state='normal')
        output_text.delete('1.0', tk.END)
        
        display = (f"Network: {results['network']}\n"
                   f"Netmask: {results['netmask']}\n"
                   f"Broadcast: {results['broadcast']}\n"
                   f"Total Hosts: {results['total_hosts']}\n"
                   f"Usable Range: {results['usable_range']}")
        
        output_text.insert(tk.END, display)
        output_text.config(state='disabled')
    else:
        messagebox.showerror("Error", "Invalid CIDR format. Try 192.168.1.0/24")

app = tk.Tk()
app.title("NetSlice")
app.geometry("500x500")

tk.Label(app, text="NetSlice Subnet Calc", font=("Arial", 14, "bold")).pack(pady=10)
entry = tk.Entry(app, font=("Arial", 12))
entry.pack(pady=10)

tk.Button(app, text="Calculate", command=on_calculate, bg="blue", fg="white").pack(pady=10)

output_text = tk.Text(app, height=10, width=50, state='disabled')
output_text.pack(pady=10)

app.mainloop()
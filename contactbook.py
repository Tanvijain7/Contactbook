import tkinter as tk
from tkinter import messagebox

class ContactManager:
    def __init__(self, master):
        self.master = master
        self.master.title("Contact Management System")
        
        self.contacts = []
        
        self.setup_ui()
    
    def setup_ui(self):
        # Labels and Entry fields for contact information
        tk.Label(self.master, text="Name:").grid(row=0, column=0, padx=10, pady=5, sticky=tk.E)
        self.entry_name = tk.Entry(self.master, width=30)
        self.entry_name.grid(row=0, column=1, padx=10, pady=5)
        
        tk.Label(self.master, text="Phone:").grid(row=1, column=0, padx=10, pady=5, sticky=tk.E)
        self.entry_phone = tk.Entry(self.master, width=30)
        self.entry_phone.grid(row=1, column=1, padx=10, pady=5)
        
        tk.Label(self.master, text="Email:").grid(row=2, column=0, padx=10, pady=5, sticky=tk.E)
        self.entry_email = tk.Entry(self.master, width=30)
        self.entry_email.grid(row=2, column=1, padx=10, pady=5)
        
        tk.Label(self.master, text="Address:").grid(row=3, column=0, padx=10, pady=5, sticky=tk.E)
        self.entry_address = tk.Entry(self.master, width=30)
        self.entry_address.grid(row=3, column=1, padx=10, pady=5)
        
        # Buttons for actions
        tk.Button(self.master, text="Add Contact", command=self.add_contact).grid(row=4, column=0, columnspan=2, pady=10)
        tk.Button(self.master, text="View Contacts", command=self.view_contacts).grid(row=5, column=0, columnspan=2, pady=10)
        
        # Search functionality
        tk.Label(self.master, text="Search by Name or Phone:").grid(row=6, column=0, padx=10, pady=5, sticky=tk.E)
        self.entry_search = tk.Entry(self.master, width=30)
        self.entry_search.grid(row=6, column=1, padx=10, pady=5)
        tk.Button(self.master, text="Search", command=self.search_contact).grid(row=7, column=0, columnspan=2, pady=10)
        
        self.label_status = tk.Label(self.master, text="")
        self.label_status.grid(row=8, column=0, columnspan=2)
        
        self.master.protocol("WM_DELETE_WINDOW", self.close_window)
    
    def add_contact(self):
        name = self.entry_name.get().strip()
        phone = self.entry_phone.get().strip()
        email = self.entry_email.get().strip()
        address = self.entry_address.get().strip()
        
        if name and phone:
            contact = {
                'name': name,
                'phone': phone,
                'email': email,
                'address': address
            }
            self.contacts.append(contact)
            self.clear_entries()
            self.label_status.config(text="Contact added successfully.", fg="green")
        else:
            messagebox.showwarning("Warning", "Name and Phone fields are required.")
    
    def view_contacts(self):
        if not self.contacts:
            messagebox.showinfo("No Contacts", "No contacts to display.")
            return
        
        view_window = tk.Toplevel(self.master)
        view_window.title("View Contacts")
        
        listbox_contacts = tk.Listbox(view_window, width=50, height=10)
        listbox_contacts.pack(padx=10, pady=10)
        
        for index, contact in enumerate(self.contacts, start=1):
            listbox_contacts.insert(tk.END, f"{index}. {contact['name']} - {contact['phone']}")
        
        def delete_contact():
            selected_index = listbox_contacts.curselection()
            if selected_index:
                del self.contacts[selected_index[0]]
                view_window.destroy()
                self.view_contacts()
            else:
                messagebox.showwarning("Warning", "Please select a contact to delete.")
        
        def update_contact():
            selected_index = listbox_contacts.curselection()
            if selected_index:
                selected_contact = self.contacts[selected_index[0]]
                UpdateContactWindow(view_window, selected_contact, self.update_contact_list)
            else:
                messagebox.showwarning("Warning", "Please select a contact to update.")
        
        tk.Button(view_window, text="Delete", command=delete_contact).pack(pady=10)
        tk.Button(view_window, text="Update", command=update_contact).pack(pady=10)
    
    def update_contact_list(self):
        self.view_contacts()
    
    def search_contact(self):
        query = self.entry_search.get().strip().lower()
        if not query:
            messagebox.showwarning("Warning", "Please enter a name or phone number to search.")
            return
        
        results = []
        for contact in self.contacts:
            if query in contact['name'].lower() or query in contact['phone']:
                results.append(contact)
        
        if results:
            search_window = tk.Toplevel(self.master)
            search_window.title("Search Results")
            
            listbox_results = tk.Listbox(search_window, width=50, height=10)
            listbox_results.pack(padx=10, pady=10)
            
            for index, result in enumerate(results, start=1):
                listbox_results.insert(tk.END, f"{index}. {result['name']} - {result['phone']}")
            
            tk.Button(search_window, text="Close", command=search_window.destroy).pack(pady=10)
        else:
            messagebox.showinfo("Search Results", "No matching contacts found.")
    
    def clear_entries(self):
        self.entry_name.delete(0, tk.END)
        self.entry_phone.delete(0, tk.END)
        self.entry_email.delete(0, tk.END)
        self.entry_address.delete(0, tk.END)
    
    def close_window(self):
        if messagebox.askokcancel("Quit", "Do you want to quit?"):
            self.master.destroy()

class UpdateContactWindow:
    def __init__(self, master, contact, callback):
        self.master = master
        self.contact = contact
        self.callback = callback
        
        self.setup_ui()
    
    def setup_ui(self):
        self.update_window = tk.Toplevel(self.master)
        self.update_window.title("Update Contact")
        
        tk.Label(self.update_window, text="Name:").grid(row=0, column=0, padx=10, pady=5, sticky=tk.E)
        self.entry_name = tk.Entry(self.update_window, width=30)
        self.entry_name.grid(row=0, column=1, padx=10, pady=5)
        self.entry_name.insert(tk.END, self.contact['name'])
        
        tk.Label(self.update_window, text="Phone:").grid(row=1, column=0, padx=10, pady=5, sticky=tk.E)
        self.entry_phone = tk.Entry(self.update_window, width=30)
        self.entry_phone.grid(row=1, column=1, padx=10, pady=5)
        self.entry_phone.insert(tk.END, self.contact['phone'])
        
        tk.Label(self.update_window, text="Email:").grid(row=2, column=0, padx=10, pady=5, sticky=tk.E)
        self.entry_email = tk.Entry(self.update_window, width=30)
        self.entry_email.grid(row=2, column=1, padx=10, pady=5)
        self.entry_email.insert(tk.END, self.contact['email'])
        
        tk.Label(self.update_window, text="Address:").grid(row=3, column=0, padx=10, pady=5, sticky=tk.E)
        self.entry_address = tk.Entry(self.update_window, width=30)
        self.entry_address.grid(row=3, column=1, padx=10, pady=5)
        self.entry_address.insert(tk.END, self.contact['address'])
        
        tk.Button(self.update_window, text="Save", command=self.save_update).grid(row=4, column=0, columnspan=2, pady=10)
    
    def save_update(self):
        updated_contact = {
            'name': self.entry_name.get().strip(),
            'phone': self.entry_phone.get().strip(),
            'email': self.entry_email.get().strip(),
            'address': self.entry_address.get().strip()
        }
        if updated_contact['name'] and updated_contact['phone']:
            index = ContactManager.contacts.index(self.contact)
            ContactManager.contacts[index] = updated_contact
            self.update_window.destroy()
            self.callback()
        else:
            messagebox.showwarning("Warning", "Name and Phone fields are required.")

if __name__ == "__main__":
    root = tk.Tk()
    app = ContactManager(root)
    root.mainloop()



def display_list(data_list):
    print("--- List Contents ---")
    for index, item in enumerate(data_list):
        print(f"Index {index}: {item}")

def display_tuple(data_tuple):
    print("\n--- Tuple Contents ---")
    for index, item in enumerate(data_tuple):
        print(f"Element {index + 1}: {item}")

def display_dictionary(data_dict):
    print("\n--- Dictionary Contents ---")
    for key, value in data_dict.items():
        print(f"{key} : {value}")


sample_list = ["Python", "Java", "C++"]
sample_tuple = ("Kiran", "Meera", "Karthik")
sample_dict = {
    "1MS23CS010": "Kiran",
    "1MS23CS011": "Meera",
    "1MS23CS012": "Karthik"
}

display_list(sample_list)
display_tuple(sample_tuple)
display_dictionary(sample_dict)

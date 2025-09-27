import pandas as pd
x = pd.read_json('fruits.json')
dic = {
    None : x
}
dic[None] = {"fruits":
    {
        "0": "Apple",
        "1": "Banana",
        "2": "Jackfruit",
        "3": "Orange",
        "4": "Watermelon",
        "5": "Mango",
        "6": "Indian Gooseberry",
        "7": "Wintermelon",
        "8": "water Apple",
        "9": "Black Plum"
    }
}
print(dic)
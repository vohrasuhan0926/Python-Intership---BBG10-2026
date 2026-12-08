#2.

def get_item_at_index(items,index):
    try:
        return items[index]
    except IndexError:
        return None
    
fruits = ["apple", "banana", "cherry"]
print(get_item_at_index(fruits,1))
print(get_item_at_index(fruits,5))
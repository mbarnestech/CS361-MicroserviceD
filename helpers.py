import os
import pickle
import sys

def exit_program():
    """
    exits the program with a code of 0 (success)
    """
    sys.exit(0)

def pickle_preferences(preferences):
    """
    takes a python object and saves it as a pickled file
    """

    file_path = "./preferences.pickle"

    with open(file_path, 'wb') as file:
        pickle.dump(preferences, file)
    
    print("preferences pickled")

def unpickle_preferences():
    """
    takes a pickled file for a particular list name
    and returns the unpickled python object
    """
    file_path = "./preferences.pickle"

    if not os.path.exists(file_path):
        return None
    
    with open(file_path, 'rb') as file:
        preferences = pickle.load(file)
    
    print("preferences unpickled")
    return preferences

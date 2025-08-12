# external imports
import os
import zmq
from dotenv import load_dotenv
import sys

success = "success"
invalid_input = "invalid input"

def get_env_variables():
    load_dotenv()
    socket_number = os.getenv("PORT_D")
    return socket_number

def set_up_server(socket_number):
    context = zmq.Context()
    socket = context.socket(zmq.REP)  # REP is the reply socket
    socket.bind(f"tcp://*:{socket_number}")
    print(f"Priority Service listening on tcp://*:{socket_number}...")
    return socket

def choose_tasks_from_lists(tasks, max_time):
    big_list = []
    for task_list in tasks:
        big_list.extend(task_list)
    return choose_tasks(big_list, max_time)

def choose_tasks(tasks, max_time):
    tasks.sort(key=lambda x: x[1])
    available_time = float(max_time)
    possible_tasks = []
    total_value = 0
    current_task = 0
    while current_task < len(tasks) and tasks[current_task][1] <= available_time:
        possible_tasks.append(tasks[current_task][0])
        total_value += tasks[current_task][2]
        current_task += 1
    return possible_tasks, total_value

def parse_message(message):
    possible_tasks, total_value = [], 0
    if message["action"] == "one_list":
        possible_tasks, total_value = choose_tasks(message["tasks"], message["max_time"])
        status = success
    elif message["action"] == "all_lists":
        possible_tasks, total_value = choose_tasks_from_lists(message["tasks"], message["max_time"])
        status = success
    elif message["action"] == "exit":
        print("Goodbye")
        sys.exit(0)
    else:
        status = invalid_input
    return status, possible_tasks, total_value


if __name__ == "__main__":
    socket_number = get_env_variables()
    socket = set_up_server(socket_number)

    while True:
        # get and parse message
        message = socket.recv_pyobj()
        status, possible_tasks, total_value = parse_message(message)
        socket.send_pyobj({"status": status, "possible_tasks": possible_tasks, "total_value": total_value})
running = None
stack = None


def change_mode(mode, *args): # *args (가변 인자) 추가
    global stack
    if (len(stack) > 0):
        # execute the current mode's finish function
        stack[-1].finish()
        # remove the current mode
        stack.pop()
    stack.append(mode)
    mode.init(*args) # init() 호출 시 *args 인자 전달


def push_mode(mode, *args): # *args (가변 인자) 추가
    global stack
    if (len(stack) > 0):
        stack[-1].pause()
    stack.append(mode)
    mode.init(*args) # init() 호출 시 *args 인자 전달


def pop_mode():
    global stack
    if (len(stack) > 0):
        # execute the current mode's finish function
        stack[-1].finish()
        # remove the current mode
        stack.pop()

    # execute resume function of the previous mode
    if (len(stack) > 0):
        stack[-1].resume()


def quit():
    global running
    running = False


def run(start_mode, *args): # *args (가변 인자) 추가
    global running, stack
    running = True
    stack = [start_mode]
    start_mode.init(*args) # init() 호출 시 *args 인자 전달

    while running:
        stack[-1].handle_events()
        stack[-1].update()
        stack[-1].draw()

    # repeatedly delete the top of the stack
    while (len(stack) > 0):
        stack[-1].finish()
        stack.pop()

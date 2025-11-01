world = [[], []]

def add_object(o, depth = 0):
    world[depth].append(o)

def update():
    for layer in world:
        for o in layer:
            o.update()

def render():
    for layer in world:
        for o in layer:
            o.draw()


def remove_object(o):
    for layer in world:
        if o in layer:
            layer.remove(o)
            return

    print("삭제하려는 오브젝트가 게임 월드에 없습니다.")

def clear():
    for layer in world:
        layer.clear()
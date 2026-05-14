member_counter = 100


def generate_member_id():

    global member_counter

    member_counter += 1

    return f"MEM{member_counter}"
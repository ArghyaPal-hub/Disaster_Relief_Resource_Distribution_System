print("=================================================")
print("|  DISASTER RELIEF RESOURCE DISTRIBUTION SYSTEM |")
print("=================================================")
resources = ["food", "water", "medical"]

camps = {
    "C1": {
        "population": 500,
        "severity": 80,
        "vulnerable": 120,
        "required": {"food": 200, "water": 300, "medical": 40},
        "delivered": {"food": 0, "water": 0, "medical": 0}
    },
    "C2": {
        "population": 350,
        "severity": 90,
        "vulnerable": 100,
        "required": {"food": 150, "water": 250, "medical": 30},
        "delivered": {"food": 0, "water": 0, "medical": 0}
    },
    "C3": {
        "population": 700,
        "severity": 60,
        "vulnerable": 200,
        "required": {"food": 280, "water": 400, "medical": 50},
        "delivered": {"food": 0, "water": 0, "medical": 0}
    },
    "C4": {
        "population": 250,
        "severity": 95,
        "vulnerable": 80,
        "required": {"food": 100, "water": 150, "medical": 20},
        "delivered": {"food": 0, "water": 0, "medical": 0}
    }
}

centres = {
    "D1": {
        "inventory": {"food": 300, "water": 500, "medical": 60}
    },
    "D2": {
        "inventory": {"food": 250, "water": 400, "medical": 50}
    }
}

graph = {
    "D1": [
        {"to": "C1", "distance": 9, "blocked": 0},
        {"to": "C2", "distance": 8, "blocked": 0},
        {"to": "C3", "distance": 11, "blocked": 0},
        {"to": "C4", "distance": 10, "blocked": 0}
    ],
    "D2": [
        {"to": "C1", "distance": 8, "blocked": 0},
        {"to": "C2", "distance": 7, "blocked": 0},
        {"to": "C3", "distance": 10, "blocked": 0},
        {"to": "C4", "distance": 9, "blocked": 0}
    ],
    "C1": [
        {"to": "D1", "distance": 9, "blocked": 0},
        {"to": "D2", "distance": 8, "blocked": 0}
    ],
    "C2": [
        {"to": "D1", "distance": 8, "blocked": 0},
        {"to": "D2", "distance": 7, "blocked": 0}
    ],
    "C3": [
        {"to": "D1", "distance": 11, "blocked": 0},
        {"to": "D2", "distance": 10, "blocked": 0}
    ],
    "C4": [
        {"to": "D1", "distance": 10, "blocked": 0},
        {"to": "D2", "distance": 9, "blocked": 0}
    ]
}

vehicle_capacity = 200


def get_remaining(camp_name, resource):
    required = camps[camp_name]["required"][resource]
    delivered = camps[camp_name]["delivered"][resource]

    return required - delivered


def calculate_priority(camp_name, resource):
    camp = camps[camp_name]

    remaining = get_remaining(camp_name, resource)
    required = camp["required"][resource]

    if required == 0:
        unmet_percentage = 0
    else:
        unmet_percentage = remaining * 100 / required

    vulnerable_percentage = (
        camp["vulnerable"] * 100 / camp["population"]
    )

    priority = (
        0.5 * camp["severity"] + 0.3 * unmet_percentage + 0.2 * vulnerable_percentage
    )

    return priority


def find_nearest_centre(camp_name, resource):
    nearest_centre = ""
    shortest_distance = 1000000000

    for centre_name in centres:
        stock = centres[centre_name]["inventory"][resource]

        if stock > 0:
            for road in graph[centre_name]:

                if road["to"] == camp_name and road["blocked"] == 0:

                    if road["distance"] < shortest_distance:
                        shortest_distance = road["distance"]
                        nearest_centre = centre_name

    result = {
        "centre": nearest_centre,
        "distance": shortest_distance
    }

    return result


def show_priorities():
    print("\n-----------------Current priorities---------------")

    for camp_name in camps:
        for resource in resources:

            remaining = get_remaining(camp_name, resource)

            if remaining > 0:
                priority = calculate_priority(camp_name, resource)

                print(
                    camp_name, "->", resource,
                    "remaining:", remaining,
                    "priority:", round(priority, 2)
                )
    print("--------------------------------------------------")


def block_road(centre_name, camp_name):
    for road in graph[centre_name]:

        if road["to"] == camp_name:
            road["blocked"] = 1

    for road in graph[camp_name]:

        if road["to"] == centre_name:
            road["blocked"] = 1

    print("\nRoad blocked:", centre_name, "->", camp_name)



def unblock_road(centre_name, camp_name):

    for road in graph[centre_name]:

        if road["to"] == camp_name:
            road["blocked"] = 0

    for road in graph[camp_name]:

        if road["to"] == centre_name:
            road["blocked"] = 0

    print("\nRoad unblocked:", centre_name, "->", camp_name)



def add_stock(centre_name, resource, amount):
    print("---------------Stock replenishment---------------")  
    centres[centre_name]["inventory"][resource] += amount

    print("Stock replenished:",centre_name,"->",resource,":",amount)
    print("-------------------------------------------------")


def is_camp_unreachable(camp_name):

    for centre_name in centres:

        for road in graph[centre_name]:

            if road["to"] == camp_name and road["blocked"] == 0:
                return False

    return True


def distribute_supplies():
    print("---------------------------------------------------")
    print("              Distributing supplies                ")
    print("---------------------------------------------------")

    delivery_number = 0
    unserved_needs = []

    while True:

        best_camp = ""
        best_resource = ""
        best_centre = ""
        best_distance = 1000000000
        best_priority = -1

        for camp_name in camps:

            for resource in resources:

                remaining = get_remaining(camp_name, resource)

                if remaining > 0:

                    centre_result = find_nearest_centre(camp_name, resource)
                    centre_name = centre_result["centre"]
                    distance = centre_result["distance"]

                    if centre_name != "":

                        priority = calculate_priority(camp_name, resource)

                        if priority > best_priority:

                            best_priority = priority
                            best_camp = camp_name
                            best_resource = resource
                            best_centre = centre_name
                            best_distance = distance

        if best_camp == "":
            break

        remaining = get_remaining(best_camp, best_resource)

        stock = centres[best_centre]["inventory"][best_resource]

        required_amount = remaining

        if required_amount > stock:
            required_amount = stock

        if required_amount > vehicle_capacity:
            required_amount = vehicle_capacity



        # Update camp and centre records
        camps[best_camp]["delivered"][best_resource] += required_amount

        centres[best_centre]["inventory"][best_resource] -= required_amount

        delivery_number += 1

        print("\nDelivery - ", delivery_number)
        print("Camp:", best_camp)
        # Priority before delivery
        print("Priority before delivery:", round(best_priority, 2))
        print("Resource:", best_resource)
        print("Centre:", best_centre)
        print("Route:", best_centre, "->", best_camp)
        print("Distance:", best_distance)
        print("Amount delivered:", required_amount)

        still_needed = get_remaining(best_camp, best_resource)

        print("Still needed:", still_needed)

        # Priority after delivery
        new_priority = calculate_priority(best_camp, best_resource)

        print("Priority After delivery:", round(new_priority, 2))

        if still_needed == 0:
            print("This requirement is complete.")

        # Recalculate all current priorities
        show_priorities()


    # Remaining resource needs
    print("\nNeeds still not served:")

    for camp_name in camps:

        for resource in resources:

            remaining = get_remaining(camp_name, resource)

            if remaining > 0:

                unserved_needs.append(camp_name + " needs " + str(remaining) + " more " + resource)

    if len(unserved_needs) == 0:
        print("None")

    else:
        for need in unserved_needs:
            print(need)

    # Unreachable camps report
    print("\nUnreachable camps:")

    unreachable_found = False

    for camp_name in camps:

        if is_camp_unreachable(camp_name):

            print(camp_name)
            unreachable_found = True

    if unreachable_found == False:
        print("None")

    # Final centre inventory report
    print("\nCentre inventories at the end:")

    for centre_name in centres:
        print(centre_name,centres[centre_name]["inventory"])

    print("\n--------------Distribution complete-----------------")


block_road("D1", "C1")

print("\nInitial stock replenishment:")
add_stock("D1", "food", 100)
add_stock("D2", "food", 500)
add_stock("D2", "water", 1000)

print("\nPriorities before deliveries:")
show_priorities()

distribute_supplies()

unblock_road("D1", "C1")

print("---------------------------------------------------")
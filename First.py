size = get_world_size()
clear()

def go_to(x, y):
	while get_pos_x() != x:
		if get_pos_x() < x:
			move(East)
		else:
			move(West)

	while get_pos_y() != y:
		if get_pos_y() < y:
			move(North)
		else:
			move(South)


def get_crop(x, y):
	if x == 0 or y == 0 or x == size - 1 or y == size - 1:
		return Entities.Tree

	if x == 1 or y == 1 or x == size - 2 or y == size - 2:
		return Entities.Carrot

	return Entities.Pumpkin


def place_crop(crop):
	if crop == Entities.Carrot or crop == Entities.Pumpkin:
		if get_ground_type() != Grounds.Soil:
			till()

	plant(crop)


def plant_cell(x, y):
	crop = get_crop(x, y)
	current = get_entity_type()

	if current == crop:
		return

	if current != None:
		if can_harvest():
			harvest()
		else:
			return

	place_crop(crop)


def check_cell(x, y):
	crop = get_crop(x, y)
	current = get_entity_type()

	if current == crop:
		if can_harvest():
			harvest()
			place_crop(crop)
		return

	plant_cell(x, y)


def plant_worker(x):
	go_to(x, 0)

	for y in range(size):
		plant_cell(x, y)

		if y < size - 1:
			move(North)

	go_to(x, 0)


def check_worker(x):
	go_to(x, 0)

	for y in range(size):
		check_cell(x, y)

		if y < size - 1:
			move(North)

	go_to(x, 0)


while True:
	drones = []

	for x in range(15):
		drone = spawn_drone(plant_worker, x)

		if drone != None:
			drones.append(drone)

	plant_worker(15)

	for drone in drones:
		wait_for(drone)

	drones = []

	for x in range(16, size):
		drone = spawn_drone(plant_worker, x)

		if drone != None:
			drones.append(drone)

	for drone in drones:
		wait_for(drone)

	drones = []

	for x in range(15):
		drone = spawn_drone(check_worker, x)

		if drone != None:
			drones.append(drone)

	check_worker(15)

	for drone in drones:
		wait_for(drone)

	drones = []

	for x in range(16, size):
		drone = spawn_drone(check_worker, x)

		if drone != None:
			drones.append(drone)

	for drone in drones:
		wait_for(drone)
		

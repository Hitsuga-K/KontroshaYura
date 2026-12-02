SIZE = 12
LAYERS = 8

set_world_size(SIZE)
change_hat(Hats.Mining_Hat)

START_Z = get_pos_z()
TARGET_Z = START_Z - LAYERS
COMPLETED = 0
FAILED = False


def go_to(x, y):
	dx = (x - get_pos_x()) % SIZE
	if dx > SIZE // 2:
		dx = dx - SIZE

	if dx > 0:
		for _ in range(dx):
			move(East)
	elif dx < 0:
		for _ in range(-dx):
			move(West)

	dy = (y - get_pos_y()) % SIZE
	if dy > SIZE // 2:
		dy = dy - SIZE

	if dy > 0:
		for _ in range(dy):
			move(North)
	elif dy < 0:
		for _ in range(-dy):
			move(South)


def return_south():
	while get_pos_y() > 0:
		move(South)


def dig_to_depth(target_z):
	current_z = get_pos_z()

	if current_z < target_z:
		return False

	while current_z > target_z:
		previous_z = current_z

		dig()
		current_z = get_pos_z()

		if current_z >= previous_z:
			return False

	return current_z == target_z


def dig_column(target_z, phase):
	x = get_pos_x()
	success = True

	for y in range(SIZE):
		if (x + y) % 2 == phase:
			if not dig_to_depth(target_z):
				success = False

		if y < SIZE - 1:
			move(North)

	return_south()
	return success


def check_column(target_z):
	success = True

	for y in range(SIZE):
		if get_pos_z() != target_z:
			success = False

		if y < SIZE - 1:
			move(North)

	return_south()
	return success


def run_dig_phase(target_z, phase):
	go_to(0, 0)
	drones = []
	success = True

	for x in range(SIZE):
		drone = spawn_drone(dig_column, target_z, phase)

		if drone != None:
			drones.append(drone)
		else:
			if not dig_column(target_z, phase):
				success = False

		if x < SIZE - 1:
			move(East)

	for drone in drones:
		if wait_for(drone) != True:
			success = False

	go_to(0, 0)
	return success


def verify_layer(target_z):
	go_to(0, 0)
	drones = []
	success = True

	for x in range(SIZE):
		drone = spawn_drone(check_column, target_z)

		if drone != None:
			drones.append(drone)
		else:
			if not check_column(target_z):
				success = False

		if x < SIZE - 1:
			move(East)

	for drone in drones:
		if wait_for(drone) != True:
			success = False

	go_to(0, 0)
	return success


for layer in range(1, LAYERS + 1):
	target_z = START_Z - layer

	if not run_dig_phase(target_z, 0):
		FAILED = True
		break

	if not run_dig_phase(target_z, 1):
		FAILED = True
		break

	if not verify_layer(target_z):
		FAILED = True
		break

	COMPLETED = layer


go_to(0, 0)
END_Z = get_pos_z()

print("Начальная глубина:", START_Z)
print("Конечная глубина:", END_Z)

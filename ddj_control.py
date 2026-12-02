def update():
	updateRate = 20.0
	diagnostics.watch(midi[0].data.channel)
	diagnostics.watch(midi[0].data.status)
	diagnostics.watch(midi[0].data.buffer[0])
	diagnostics.watch(midi[0].data.buffer[1])
	channel = midi[0].data.channel
	status = midi[0].data.status
	control = midi[0].data.buffer[0]
	value = midi[0].data.buffer[1]
	global x
	if channel == 0:
		if value == 65:
			# diagnostics.debug("Should go up {0}", x)
			x += (1.0 * updateRate)
		if value == 63:
			# diagnostics.debug("Should go down {0}", x)
			x -= (1.0 * updateRate)
	if x > vJoy[0].axisMax:
		x = -vJoy[0].axisMax
		# diagnostics.debug("Over maximum, setting to {0}", -vJoy[0].axisMax)
	if x < -vJoy[0].axisMax:
		x = vJoy[0].axisMax
		# diagnostics.debug("Under minimum, setting to {0}", vJoy[0].axisMax)
	vJoy[0].x = x
	# vJoy[0].y = y
			
if starting:
	x = 0
	midi[0].update += update

# Renode script: two STM32F4 Discovery machines using Renode's built-in platform.
# NOTE: no firmware is loaded; the boards are created and UART analyzers opened.
# The sensor/actuator programs in firmware/ are ROS 2 *host* binaries and cannot
# run on these emulated MCUs (see README, "Limitations").

mach create "sensor_node"
machine LoadPlatformDescription @platforms/boards/stm32f4_discovery.repl

mach create "actuator_node"
machine LoadPlatformDescription @platforms/boards/stm32f4_discovery.repl

mach set "sensor_node"
showAnalyzer sysbus.usart2

mach set "actuator_node"
showAnalyzer sysbus.usart2

echo "OT Network Simulation Configuration Complete"

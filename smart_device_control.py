"""
Smart Device Control System
This module demonstrates OOP concepts including inheritance, polymorphism, 
encapsulation, and abstraction with a scalable device control system.
"""


# Part A: Base Device Class
class Device:
    """
    Base class for all devices in the system.
    Provides common behavior and interface for all device types.
    """
    
    def __init__(self, name):
        """
        Initialize a device with a name and internal state.
        
        Args:
            name (str): The name of the device
        """
        self.name = name
        self._is_on = False  # Private attribute - not directly modifiable
    
    def start(self):
        """
        Start the device. To be implemented by subclasses.
        This is an abstract method pattern.
        """
        raise NotImplementedError("Subclasses must implement start() method")
    
    def stop(self):
        """
        Stop the device. To be implemented by subclasses.
        This is an abstract method pattern.
        """
        raise NotImplementedError("Subclasses must implement stop() method")
    
    def is_on(self):
        """
        Check if the device is currently ON.
        External code can check status but cannot modify it directly.
        
        Returns:
            bool: True if device is ON, False otherwise
        """
        return self._is_on
    
    def get_status(self):
        """
        Get the current status of the device.
        
        Returns:
            str: Device status message
        """
        status = "ON" if self._is_on else "OFF"
        return f"{self.name} is {status}"


# Part B: Device Types

class Motor(Device):
    """
    Motor device that can be turned on and off.
    Implements specific behavior for motor operations.
    """
    
    def start(self):
        """Turn on the motor."""
        self._is_on = True
        print("Motor has started")
    
    def stop(self):
        """Turn off the motor."""
        self._is_on = False
        print("Motor has stopped")


class Light(Device):
    """
    Light device that can be switched on and off.
    Implements specific behavior for light operations.
    """
    
    def start(self):
        """Switch on the light."""
        self._is_on = True
        print("Light switched on")
    
    def stop(self):
        """Switch off the light."""
        self._is_on = False
        print("Light switched off")


class Fan(Device):
    """
    Fan device that can be turned on and off.
    Example of how new devices can be added in the future.
    """
    
    def start(self):
        """Turn on the fan."""
        self._is_on = True
        print("Fan has started")
    
    def stop(self):
        """Turn off the fan."""
        self._is_on = False
        print("Fan has stopped")


# Part C & D: Controller Class
class Controller:
    """
    Generic controller that works with any device type.
    This controller is independent of specific device implementations,
    demonstrating the Open/Closed Principle and polymorphism.
    """
    
    def __init__(self, device):
        """
        Initialize controller with a device.
        
        Args:
            device (Device): Any device object that inherits from Device class
        """
        self.device = device
    
    def operate_device(self):
        """
        Operate the device by turning it ON and then OFF.
        This method works with any device type without modification.
        """
        print(f"\n--- Operating {self.device.name} ---")
        self.device.start()
        print(f"Status: {self.device.get_status()}")
        self.device.stop()
        print(f"Status: {self.device.get_status()}")


# Part F: Testing - Driver Code
def main():
    """
    Main function to demonstrate the smart device control system.
    Creates device objects, controllers, and runs them.
    """
    print("=" * 50)
    print("Smart Device Control System")
    print("=" * 50)
    
    # Create Motor device and controller
    motor = Motor("Motor")
    motor_controller = Controller(motor)
    motor_controller.operate_device()
    
    # Create Light device and controller
    light = Light("Light")
    light_controller = Controller(light)
    light_controller.operate_device()
    
    # Create Fan device and controller (demonstrating extensibility)
    fan = Fan("Fan")
    fan_controller = Controller(fan)
    fan_controller.operate_device()
    
    # Demonstrate encapsulation - we can check status but not directly modify it
    print("\n" + "=" * 50)
    print("Demonstrating Encapsulation")
    print("=" * 50)
    print(f"Motor is on: {motor.is_on()}")
    print(f"Light is on: {light.is_on()}")
    print(f"Fan is on: {fan.is_on()}")
    
    # Try to turn on devices and check status
    print("\n" + "=" * 50)
    print("Turning devices ON")
    print("=" * 50)
    motor.start()
    light.start()
    fan.start()
    
    print(f"\nMotor is on: {motor.is_on()}")
    print(f"Light is on: {light.is_on()}")
    print(f"Fan is on: {fan.is_on()}")


if __name__ == "__main__":
    main()

from setuptools import find_packages, setup

package_name = 'rover_pilot'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/rover.launch.py']),

    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='fossbot',
    maintainer_email='fossbot@todo.todo',
    description='Mouse drive and telemetry for FOSSBot',
    license='TODO',
    entry_points={
        'console_scripts': [
            'mouse_drive = rover_pilot.mouse_drive:main',
            'telemetry = rover_pilot.telemetry:main',
        ],
    },
)
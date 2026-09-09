from setuptools import find_packages, setup

package_name = 'first_package'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='smarty',
    maintainer_email='martina.megla25@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    #adding the nodes files and names
    entry_points={
        'console_scripts': [
            #name_executable = name_package.name_script:name_function
            "example_node_executable = first_package.move_turtle:main",
            "example_node_executable_param = first_package.move_turtle_param:main",
            "executable_action_server = first_package.factorial_action_server:main",
            "executable_action_client = first_package.factorial_action_client:main"
        ],
    },
)


project_name = "ModelPilot"             # String
version = 1                             # Integer
completion = 10.5                       # Float
is_active = True                        # Boolean

technologies = ["Python", "Docker", "FastAPI"]  # List

project_details = {
    "name": "ModelPilot",
    "language": "Python",
    "status": "Development"
}                                       # Dictionary

print("PROJECT INFORMATION")
print("--------------------")

print("Name:", project_name)
print("Version:", version)
print("Completion:", completion)
print("Active:", is_active)
print("Technologies:", technologies)
print("Details:", project_details)

print("\nDATA TYPES")
print(type(project_name))
print(type(version))
print(type(completion))
print(type(is_active))
print(type(technologies))
print(type(project_details))

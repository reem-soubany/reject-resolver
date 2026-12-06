print("Reject Resolver is starting up!")

reject_code = "75"
print("Claim rejected with code", reject_code)

if reject_code == "79":
    print("This means: Refill Too Soon")
elif reject_code == "75":
    print("This means: Prior Authorization Required")
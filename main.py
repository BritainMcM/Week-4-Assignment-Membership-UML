from objects import Membership

def main():
    print("MEMBERSHIP MANAGEMENT SYSTEM")
    print()
    
    # create Membership objects
    member1 = Membership("M001", "Mark Johnson", True)
    member2 = Membership("M002", "Bob Smith", False)
    member3 = Membership("M003", "James Stewart", True)
    
    # show initial status
    print("\nInitial Status:")
    for member in [member1, member2, member3]:
        print(f"- {member.getMemberStatus()}")
    
    # using renewMembership() method
    print(f"\n{member2.memberName}'s membership expired!")
    print(f"Renewing... {member2.renewMembership()}")
    print(f"New status: {member2.getMemberStatus()}")
    
    # show all members
    print("\nAll Members:")
    print(member1)
    print(member2)
    print(member3)

if __name__ == "__main__":
    main()
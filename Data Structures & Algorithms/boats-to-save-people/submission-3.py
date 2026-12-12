class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people = sorted(people)
        numBoats = 0
        currBoatPeople = 0

        left = 0
        right = len(people) - 1

        while left <= right:
            currBoatPeople += people[right]
            right -= 1

            if people[left] + currBoatPeople <= limit:
                currBoatPeople += people[left]
                left += 1
            
            numBoats += 1
            currBoatPeople = 0

        if currBoatPeople > 0:
            numBoats += 1

        return numBoats

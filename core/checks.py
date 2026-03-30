from enum import Enum

#Make a nice degree of success class for ease of use later.
class degree_of_success(Enum):
    CRIT_FAIL = 0
    FAIL = 1
    SUCCESS = 2
    CRIT_SUCCESS = 3


#Class for checks/saves.
class check:
    def __init__(self, bonus : int,DC : int):
        self.bonus = bonus
        self.DC = DC
        self.probs = self.compute_probabilities()

    def compute_probabilities(self) -> dict:
        #Initialize possible results
        results = {degree_of_success.CRIT_FAIL: 0, degree_of_success. FAIL : 0, degree_of_success.SUCCESS : 0, degree_of_success.CRIT_SUCCESS : 0}
        for roll in range(1,21):
            #Determine base result
            total = roll+self.bonus
            if total <= self.DC-10:
                result = degree_of_success.CRIT_FAIL
            elif total < self.DC:
                result = degree_of_success.FAIL
            elif total >= self.DC + 10:
                result = degree_of_success.CRIT_SUCCESS
            else:
                result = degree_of_success.SUCCESS

            #Handle nat-1 and nat-20's:
            if roll == 1:
                result = degree_of_success(max(result.value-1, 0)) #Decrease DoS, or if already crit fail, keep that result.
            if roll == 20:
                result = degree_of_success(min(result.value+1, 3)) #Increase DoS, or if already crit success, keep that result.
            results[result] += 1
            
        for key in results:
            results[key] /=20 #divide by 20 to make this a probability
        return results

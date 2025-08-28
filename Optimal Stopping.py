# Optimal Stopping (37% Rule) — Simple Simulator
# Question: "How often does the 37% rule actually pick the best option?"

import random

def findIndexOfMax(values):  # Return index of the largest value (left-most if tie).
    bestIndex = 0
    bestValue = values[0]
    index = 1
    while index < len(values):
        if values[index] > bestValue:
            bestValue = values[index]
            bestIndex = index
        index += 1
    return bestIndex

def findRankOfChoice(values, choiceIndex): # Return the rank (1 = best) of the chosen value among all values. 1 means it is the maximum, 2 means second-best, etc.
    chosenValue = values[choiceIndex]
    countGreater = 0
    index = 0
    while index < len(values):
        if values[index] > chosenValue:
            countGreater += 1
        index += 1
    return countGreater + 1

def runOneTrial(numCandidates, costPerSkip):
    """
    Run one trial with numCandidates.
    Candidate values are random in [0,1).
    Apply the 37% rule: observe first floor(0.37*numCandidates) without picking,
    then pick the next value that beats the observed maximum.
    If none beats it, pick the last candidate.
    Returns: success (True/False), rank (1 = best), netPayOff
    """
    # Generate random "qualities"
    candidateValues = []
    index = 0
    while index < numCandidates:
        candidateValues.append(random.random())
        index += 1

    bestIndex = findIndexOfMax(candidateValues)

    # Observe phase
    observeCount = int(0.37 * numCandidates)  # number to observe (no selection)
    if observeCount > 0:
        observedMax = candidateValues[0]
        index = 1
        while index < observeCount:
            if candidateValues[index] > observedMax:
                observedMax = candidateValues[index]
            index += 1
    else:
        observedMax = -1.0  # ensures we pick the first candidate

    # Select phase
    choiceIndex = -1
    index = observeCount
    while index < numCandidates:
        if candidateValues[index] > observedMax:
            choiceIndex = index
            break
        index += 1

    if choiceIndex == -1:
        choiceIndex = numCandidates - 1  # pick the last if none beat observedMax

    success = (choiceIndex == bestIndex)
    rank = findRankOfChoice(candidateValues, choiceIndex)

    stepsWaited = choiceIndex
    chosenValue = candidateValues[choiceIndex]
    netPayOff = chosenValue - (costPerSkip * stepsWaited)

    return success, rank, netPayOff

def runSimulation(numCandidates=100, numTrials=5000, costPerSkip=0.01):
    """Run many trials; print success rate and average rank."""
    numSuccesses = 0
    totalRank = 0
    totalNetPayoff = 0.0

    trial = 0
    while trial < numTrials:
        trialSuccess, rank, netPayOff = runOneTrial(numCandidates, costPerSkip)
        if trialSuccess:
            numSuccesses += 1
        totalRank += rank
        totalNetPayoff += netPayOff
        trial += 1

    successRate = (numSuccesses / float(numTrials)) * 100.0
    averageRank = totalRank / float(numTrials)
    averageNetPayOff = totalNetPayoff / float(numTrials)

    print("Optimal Stopping — 37% Rule")
    print("Candidates (N): " + str(numCandidates) + " | Trials: " + str(numTrials))
    print("Success rate (picked true best): " + str(round(successRate, 1)) + "%")
    print("Average rank of chosen candidate (1 = best): " + str(round(averageRank, 2)))
    print("Average NET payoff (value - cost*skips): " + str(round(averageNetPayOff, 4)))

numCandidates = 100
numTrials = 5000
costPerSkip = 0.01
runSimulation(numCandidates, numTrials, costPerSkip)

Feature: The long, short and fast formulations differ where the data reaches an edge
  osemosys.txt (long) names every accounting quantity as a variable. osemosys_short.txt (short)
  writes those variables out in the constraints and the objective, and osemosys_fast.txt (fast)
  also leaves out the terms its helper sets prove zero. On most data the three give the same
  objective; each scenario here shows data on which they do not, and each objective was
  matched by GLPK on the matching MathProg file.

  Scenario: Fast leaves out the storage salvage credit
    Upstream issue: https://github.com/OSeMOSYS/OSeMOSYS_GNU_MathProg/issues/106
    osemosys_fast.txt:343 writes "- - SalvageValueStorage" in the objective and comments out SI7 and SI8,
    so fast credits no salvage for storage that outlives the model period: 274 against 274 - 140.34 / 1.05.

    Given the set REGION holds R1
    And the set YEAR holds 2020
    And the set TIMESLICE holds DAY, NIGHT
    And the set FUEL holds ELC
    And the set TECHNOLOGY holds SOLAR, BATTERY
    And the set MODE_OF_OPERATION holds 1, 2
    And the set DAILYTIMEBRACKET holds 1, 2
    And YearSplit is
      | TIMESLICE | YEAR | VALUE |
      | *         | *    | 0.5   |
    And Conversionls is
      | TIMESLICE | SEASON | VALUE |
      | *         | 1      | 1     |
    And Conversionld is
      | TIMESLICE | DAYTYPE | VALUE |
      | *         | 1       | 1     |
    And Conversionlh is
      | TIMESLICE | DAILYTIMEBRACKET | VALUE |
      | DAY       | 1                | 1     |
      | NIGHT     | 2                | 1     |
    And SpecifiedAnnualDemand is
      | REGION | FUEL | YEAR | VALUE |
      | R1     | ELC  | *    | 100   |
    And SpecifiedDemandProfile is
      | REGION | FUEL | TIMESLICE | YEAR | VALUE |
      | R1     | ELC  | NIGHT     | *    | 1     |
    And OutputActivityRatio is
      | REGION | TECHNOLOGY | FUEL | MODE_OF_OPERATION | YEAR | VALUE |
      | R1     | SOLAR      | ELC  | 1                 | *    | 1     |
      | R1     | BATTERY    | ELC  | 2                 | *    | 1     |
    And InputActivityRatio is
      | REGION | TECHNOLOGY | FUEL | MODE_OF_OPERATION | YEAR | VALUE |
      | R1     | BATTERY    | ELC  | 1                 | *    | 1     |
    And TechnologyToStorage is
      | REGION | TECHNOLOGY | STORAGE | MODE_OF_OPERATION | VALUE |
      | R1     | BATTERY    | DAM     | 1                 | 1     |
    And TechnologyFromStorage is
      | REGION | TECHNOLOGY | STORAGE | MODE_OF_OPERATION | VALUE |
      | R1     | BATTERY    | DAM     | 2                 | 1     |
    And CapacityFactor is
      | REGION | TECHNOLOGY | TIMESLICE | YEAR | VALUE |
      | R1     | SOLAR      | NIGHT     | *    | 0     |
    And StorageMaxChargeRate is
      | REGION | STORAGE | VALUE |
      | R1     | DAM     | 1000  |
    And StorageMaxDischargeRate is
      | REGION | STORAGE | VALUE |
      | R1     | DAM     | 1000  |
    And ResidualStorageCapacity is
      | REGION | STORAGE | YEAR | VALUE |
      | R1     | DAM     | *    | 0     |
    And OperationalLifeStorage is
      | REGION | STORAGE | VALUE |
      | R1     | DAM     | 2     |
    And CapitalCostStorage is
      | REGION | STORAGE | YEAR | VALUE |
      | R1     | DAM     | *    | 1000  |
    When the model is solved
    Then the objective is 140.3414634 for long and short
    And the objective is 274 for fast

  Scenario: Fast's renewable target leaves out YearSplit on the fuel side
    Upstream issue: https://github.com/OSeMOSYS/OSeMOSYS_GNU_MathProg/issues/113
    osemosys_fast.txt:530 (RE4) sums the tagged fuel rates without YearSplit, so with two half-year
    time slices the target doubles: solar makes 80 of 100 at cost 2 instead of 40.

    Given the set REGION holds R1
    And the set YEAR holds 2020
    And the set TIMESLICE holds DAY, NIGHT
    And the set FUEL holds ELC
    And the set TECHNOLOGY holds COAL, SOLAR
    And YearSplit is
      | TIMESLICE | YEAR | VALUE |
      | *         | *    | 0.5   |
    And OutputActivityRatio is
      | REGION | TECHNOLOGY | FUEL | MODE_OF_OPERATION | YEAR | VALUE |
      | R1     | *          | ELC  | 1                 | *    | 1     |
    And AccumulatedAnnualDemand is
      | REGION | FUEL | YEAR | VALUE |
      | R1     | ELC  | *    | 100   |
    And VariableCost is
      | REGION | TECHNOLOGY | MODE_OF_OPERATION | YEAR | VALUE |
      | R1     | COAL       | 1                 | *    | 1     |
      | R1     | SOLAR      | 1                 | *    | 2     |
    And RETagFuel is
      | REGION | FUEL | YEAR | VALUE |
      | R1     | ELC  | *    | 1     |
    And RETagTechnology is
      | REGION | TECHNOLOGY | YEAR | VALUE |
      | R1     | SOLAR      | *    | 1     |
    And REMinProductionTarget is
      | REGION | YEAR | VALUE |
      | R1     | *    | 0.4   |
    When the model is solved
    Then the objective is 136.6260102 for long and short
    And the objective is 175.6620131 for fast

  Scenario: Fast's salvage ignores the depreciation method
    Upstream issue: https://github.com/OSeMOSYS/OSeMOSYS_GNU_MathProg/issues/104
    osemosys_fast.txt:470-471 (SV1, SV2) pick sinking-fund or straight-line salvage on the discount rate
    alone, so DepreciationMethod 2 with a discount rate gets the sinking fund: 76.80 instead of 75.

    Given the set REGION holds R1
    And the set YEAR holds 2020
    And the set TIMESLICE holds ALLYEAR
    And the set FUEL holds ELC
    And the set TECHNOLOGY holds PLANT
    And YearSplit is
      | TIMESLICE | YEAR | VALUE |
      | ALLYEAR   | *    | 1     |
    And OutputActivityRatio is
      | REGION | TECHNOLOGY | FUEL | MODE_OF_OPERATION | YEAR | VALUE |
      | R1     | PLANT      | ELC  | 1                 | *    | 1     |
    And SpecifiedAnnualDemand is
      | REGION | FUEL | YEAR | VALUE |
      | R1     | ELC  | *    | 100   |
    And SpecifiedDemandProfile is
      | REGION | FUEL | TIMESLICE | YEAR | VALUE |
      | R1     | ELC  | ALLYEAR   | *    | 1     |
    And CapitalCost is
      | REGION | TECHNOLOGY | YEAR | VALUE |
      | R1     | PLANT      | *    | 1     |
    And OperationalLife is
      | REGION | TECHNOLOGY | VALUE |
      | R1     | PLANT      | 4     |
    And DepreciationMethod is
      | REGION | VALUE |
      | R1     | 2     |
    When the model is solved
    Then the objective is 28.57142857 for long and short
    And the objective is 26.85826977 for fast

  Scenario: Fast drops a mode with no link
    osemosys_fast.txt sums activity over MODEperTECHNOLOGY, which holds no mode of a technology
    without an activity ratio, so its activity lower limit (AAC3) cannot be met.

    Given the set REGION holds R1
    And the set YEAR holds 2020
    And the set TIMESLICE holds ALLYEAR
    And the set FUEL holds ELC
    And the set TECHNOLOGY holds IDLE
    And YearSplit is
      | TIMESLICE | YEAR | VALUE |
      | ALLYEAR   | *    | 1     |
    And VariableCost is
      | REGION | TECHNOLOGY | MODE_OF_OPERATION | YEAR | VALUE |
      | R1     | IDLE       | 1                 | *    | 1     |
    And TotalTechnologyAnnualActivityLowerLimit is
      | REGION | TECHNOLOGY | YEAR | VALUE |
      | R1     | IDLE       | *    | 10    |
    When the model is solved
    Then the objective is 9.759000729 for long and short
    And the model is infeasible for fast

  Scenario: Short and fast allow a negative emission ratio
    Long bounds AnnualTechnologyEmissionByMode at zero (E1), so a mode with a negative ratio cannot run;
    short and fast write the emission out and the cheaper capture plant meets the demand.

    Given the set REGION holds R1
    And the set YEAR holds 2020
    And the set TIMESLICE holds ALLYEAR
    And the set FUEL holds ELC
    And the set TECHNOLOGY holds COAL, CAPTURE
    And YearSplit is
      | TIMESLICE | YEAR | VALUE |
      | ALLYEAR   | *    | 1     |
    And OutputActivityRatio is
      | REGION | TECHNOLOGY | FUEL | MODE_OF_OPERATION | YEAR | VALUE |
      | R1     | *          | ELC  | 1                 | *    | 1     |
    And AccumulatedAnnualDemand is
      | REGION | FUEL | YEAR | VALUE |
      | R1     | ELC  | *    | 100   |
    And VariableCost is
      | REGION | TECHNOLOGY | MODE_OF_OPERATION | YEAR | VALUE |
      | R1     | COAL       | 1                 | *    | 2     |
      | R1     | CAPTURE    | 1                 | *    | 1     |
    And EmissionActivityRatio is
      | REGION | TECHNOLOGY | EMISSION | MODE_OF_OPERATION | YEAR | VALUE |
      | R1     | CAPTURE    | CO2      | 1                 | *    | -1    |
    When the model is solved
    Then the objective is 195.1800146 for long
    And the objective is 97.59000729 for short and fast

  Scenario: Short and fast refuse demand for a fuel nothing produces
    Long frees Production of a fuel with no output ratio (EBa7 is filtered out), so demand for it
    is met from nothing; short and fast balance the demand against an empty sum.

    Given the set REGION holds R1
    And the set YEAR holds 2020
    And the set TIMESLICE holds ALLYEAR
    And the set FUEL holds ELC
    And the set TECHNOLOGY holds PLANT
    And YearSplit is
      | TIMESLICE | YEAR | VALUE |
      | ALLYEAR   | *    | 1     |
    And SpecifiedAnnualDemand is
      | REGION | FUEL | YEAR | VALUE |
      | R1     | ELC  | *    | 100   |
    And SpecifiedDemandProfile is
      | REGION | FUEL | TIMESLICE | YEAR | VALUE |
      | R1     | ELC  | ALLYEAR   | *    | 1     |
    When the model is solved
    Then the objective is 0 for long
    And the model is infeasible for short and fast

  Scenario: Short and fast weigh storage per time slice
    Two time slices map to one bracket. Long multiplies the summed discharge rate by the summed
    YearSplit (S3); short and fast sum each slice's rate times its own YearSplit, so the storage
    start of 50 meets 25 of the demand in long and 50 in short and fast.

    Given the set REGION holds R1
    And the set YEAR holds 2020
    And the set TIMESLICE holds EARLY, LATE
    And the set FUEL holds ELC
    And the set TECHNOLOGY holds GAS, BATTERY
    And YearSplit is
      | TIMESLICE | YEAR | VALUE |
      | *         | *    | 0.5   |
    And Conversionls is
      | TIMESLICE | SEASON | VALUE |
      | *         | 1      | 1     |
    And Conversionld is
      | TIMESLICE | DAYTYPE | VALUE |
      | *         | 1       | 1     |
    And Conversionlh is
      | TIMESLICE | DAILYTIMEBRACKET | VALUE |
      | *         | 1                | 1     |
    And AccumulatedAnnualDemand is
      | REGION | FUEL | YEAR | VALUE |
      | R1     | ELC  | *    | 100   |
    And OutputActivityRatio is
      | REGION | TECHNOLOGY | FUEL | MODE_OF_OPERATION | YEAR | VALUE |
      | R1     | *          | ELC  | 1                 | *    | 1     |
    And TechnologyFromStorage is
      | REGION | TECHNOLOGY | STORAGE | MODE_OF_OPERATION | VALUE |
      | R1     | BATTERY    | DAM     | 1                 | 1     |
    And VariableCost is
      | REGION | TECHNOLOGY | MODE_OF_OPERATION | YEAR | VALUE |
      | R1     | GAS        | 1                 | *    | 1     |
    And StorageLevelStart is
      | REGION | STORAGE | VALUE |
      | R1     | DAM     | 50    |
    And StorageMaxDischargeRate is
      | REGION | STORAGE | VALUE |
      | R1     | DAM     | 1000  |
    When the model is solved
    Then the objective is 73.19250547 for long
    And the objective is 48.79500365 for short and fast

  Scenario: Fast reads the current day type in SC2
    Upstream issue: https://github.com/OSeMOSYS/OSeMOSYS_GNU_MathProg/issues/114
    SC2 bounds the level within the last day of the previous day type. osemosys_fast.txt:440-441
    read the net charge of the current day type, so fast misses the peak after the charge on the
    last day of day type 1 and builds 0.274 less storage.

    Given the set REGION holds R1
    And the set YEAR holds 2020
    And the set TIMESLICE holds D1B1, D1B2, D2B1, D2B2
    And the set FUEL holds ELC
    And the set TECHNOLOGY holds SOLAR, BATTERY
    And the set MODE_OF_OPERATION holds 1, 2
    And the set DAYTYPE holds 1, 2
    And the set DAILYTIMEBRACKET holds 1, 2
    And YearSplit is
      | TIMESLICE | YEAR | VALUE |
      | *         | *    | 0.25  |
    And Conversionls is
      | TIMESLICE | SEASON | VALUE |
      | *         | 1      | 1     |
    And Conversionld is
      | TIMESLICE | DAYTYPE | VALUE |
      | D1B1      | 1       | 1     |
      | D1B2      | 1       | 1     |
      | D2B1      | 2       | 1     |
      | D2B2      | 2       | 1     |
    And Conversionlh is
      | TIMESLICE | DAILYTIMEBRACKET | VALUE |
      | D1B1      | 1                | 1     |
      | D1B2      | 2                | 1     |
      | D2B1      | 1                | 1     |
      | D2B2      | 2                | 1     |
    And SpecifiedAnnualDemand is
      | REGION | FUEL | YEAR | VALUE |
      | R1     | ELC  | *    | 100   |
    And SpecifiedDemandProfile is
      | REGION | FUEL | TIMESLICE | YEAR | VALUE |
      | R1     | ELC  | D1B2      | *    | 0.5   |
      | R1     | ELC  | D2B1      | *    | 0.5   |
    And OutputActivityRatio is
      | REGION | TECHNOLOGY | FUEL | MODE_OF_OPERATION | YEAR | VALUE |
      | R1     | SOLAR      | ELC  | 1                 | *    | 1     |
      | R1     | BATTERY    | ELC  | 2                 | *    | 1     |
    And InputActivityRatio is
      | REGION | TECHNOLOGY | FUEL | MODE_OF_OPERATION | YEAR | VALUE |
      | R1     | BATTERY    | ELC  | 1                 | *    | 1     |
    And TechnologyToStorage is
      | REGION | TECHNOLOGY | STORAGE | MODE_OF_OPERATION | VALUE |
      | R1     | BATTERY    | DAM     | 1                 | 1     |
    And TechnologyFromStorage is
      | REGION | TECHNOLOGY | STORAGE | MODE_OF_OPERATION | VALUE |
      | R1     | BATTERY    | DAM     | 2                 | 1     |
    And CapacityFactor is
      | REGION | TECHNOLOGY | TIMESLICE | YEAR | VALUE |
      | R1     | SOLAR      | *         | *    | 0     |
      | R1     | SOLAR      | D1B1      | *    | 1     |
    And StorageMaxChargeRate is
      | REGION | STORAGE | VALUE |
      | R1     | DAM     | 1000  |
    And StorageMaxDischargeRate is
      | REGION | STORAGE | VALUE |
      | R1     | DAM     | 1000  |
    And StorageLevelStart is
      | REGION | STORAGE | VALUE |
      | R1     | DAM     | 1     |
    And ResidualStorageCapacity is
      | REGION | STORAGE | YEAR | VALUE |
      | R1     | DAM     | *    | 0     |
    And OperationalLifeStorage is
      | REGION | STORAGE | VALUE |
      | R1     | DAM     | 1     |
    And CapitalCostStorage is
      | REGION | STORAGE | YEAR | VALUE |
      | R1     | DAM     | *    | 1000  |
    When the model is solved
    Then the objective is 3153.64 for long and short
    And the objective is 2879.64 for fast

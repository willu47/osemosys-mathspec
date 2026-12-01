OSeMOSYS 2017\_11\_08, the Open Source energy MOdelling SYStem, translated from the GNU MathProg file osemosys.txt. It finds the least discounted cost of meeting demand for fuels in every region, over the whole model period, by choosing new capacity, activity, storage and trade. Each constraint keeps the name it has in the MathProg file. Where the MathProg file computes a value from the coordinates of YEAR (`y - min(YEAR)`, `max(YEAR) - y`), the data supplies it as a parameter (YearsSinceStart, YearsUntilEnd), because an expression here cannot read a dimension's coordinates. A lag of one year, season or day type (`y-1`, `ls-1`, `ld-1`) is a shift of one position, so the file assumes, as OSeMOSYS does, that YEAR, SEASON and DAYTYPE are consecutive integers. The default values of OSeMOSYS parameters, such as -1 for "no limit", are data preparation: the data arrives with them filled in, as otoole writes it.

#### Sets

| Symbol | Meaning |
|---|---|
| $`\mathcal{D}`$ | index $`d`$ — `DAILYTIMEBRACKET` — the brackets a day is divided into, integers in their chronological order |
| $`\mathcal{A}`$ | index $`a`$ — `DAYTYPE` — day types, consecutive integers in their chronological order |
| $`\mathcal{E}`$ | index $`e`$ — `EMISSION` — emissions, any output tracked and penalised or capped |
| $`\mathcal{F}`$ | index $`f`$ — `FUEL` — fuels, energy carriers and energy services |
| $`\mathcal{M}`$ | index $`m`$ — `MODE_OF_OPERATION` — the modes a technology runs in, each with its own input and output ratios |
| $`\mathcal{R}`$ | index $`r`$ — `REGION` with $`\mathrm{TradeReverse}: \mathcal{R} \times \mathcal{G} \to \mathcal{G} \times \mathcal{R}`$ — regions, each balancing its own fuels |
| $`\mathcal{S}`$ | index $`s`$ — `SEASON` — seasons, consecutive integers in their chronological order |
| $`\mathcal{T}`$ | index $`t`$ — `STORAGE` — storage facilities |
| $`\mathcal{C}`$ | index $`c`$ — `TECHNOLOGY` — technologies, anything that converts, stores or delivers a fuel |
| $`\mathcal{I}`$ | index $`i`$ — `TIMESLICE` — the time slices a year is divided into |
| $`\mathcal{Y}`$ | index $`y`$ — `YEAR` — years of the model period, consecutive integers |
| $`\mathcal{G}`$ | index $`g`$ — `_REGION` with $`\mathrm{TradeReverse}: \mathcal{R} \times \mathcal{G} \to \mathcal{G} \times \mathcal{R}`$ — the same labels as REGION, standing for the other end of a trade route — OSeMOSYS's `rr` |

#### Parameters

| Symbol | Meaning |
|---|---|
| $`\mathrm{AccumulatedAnnualDemand}`$ | `AccumulatedAnnualDemand` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{Y}`$ — an annual demand for a fuel that may be met at any time of the year |
| $`\mathrm{AnnualEmissionLimit}`$ | `AnnualEmissionLimit` over $`\mathcal{E} \times \mathcal{R} \times \mathcal{Y}`$ — the most emission a year may release; -1 for no limit |
| $`\mathrm{AnnualExogenousEmission}`$ | `AnnualExogenousEmission` over $`\mathcal{E} \times \mathcal{R} \times \mathcal{Y}`$ — emission released in a year by anything outside the model |
| $`\mathrm{AvailabilityFactor}`$ | `AvailabilityFactor` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the share of the year capacity is available, after planned maintenance |
| $`\mathrm{CapacityFactor}`$ | `CapacityFactor` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{I} \times \mathcal{Y}`$ — the most a unit of capacity can run in a time slice, per unit |
| $`\mathrm{CapacityOfOneTechnologyUnit}`$ | `CapacityOfOneTechnologyUnit` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the size of one unit where capacity is built in whole units; zero where it is continuous |
| $`\mathrm{CapacityToActivityUnit}`$ | `CapacityToActivityUnit` over $`\mathcal{R} \times \mathcal{C}`$ — the activity one unit of capacity yields when run for a whole year |
| $`\mathrm{CapitalCost}`$ | `CapitalCost` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the cost of one unit of new capacity |
| $`\mathrm{CapitalCostStorage}`$ | `CapitalCostStorage` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the cost of one unit of new storage capacity |
| $`\mathrm{Conversionld}`$ | `Conversionld` over $`\mathcal{A} \times \mathcal{I}`$ — one where the time slice falls on the day type, zero elsewhere |
| $`\mathrm{Conversionlh}`$ | `Conversionlh` over $`\mathcal{D} \times \mathcal{I}`$ — one where the time slice falls in the daily time bracket, zero elsewhere |
| $`\mathrm{Conversionls}`$ | `Conversionls` over $`\mathcal{S} \times \mathcal{I}`$ — one where the time slice falls in the season, zero elsewhere |
| $`\mathrm{DailyTimeBracketCount}`$ | `DailyTimeBracketCount` (scalar) — how many daily time brackets there are, data prep — the width of a window that reaches back to the first bracket of the day from any other |
| $`\mathrm{DaySplit}`$ | `DaySplit` over $`\mathcal{D} \times \mathcal{Y}`$ — the fraction of a year one daily time bracket stands for |
| $`\mathrm{DaysInDayType}`$ | `DaysInDayType` over $`\mathcal{A} \times \mathcal{S} \times \mathcal{Y}`$ — how many days of the day type one week of the season holds |
| $`\mathrm{DepreciationMethod}`$ | `DepreciationMethod` over $`\mathcal{R}`$ — 1 for sinking-fund depreciation, 2 for straight-line depreciation |
| $`\mathrm{DiscountRate}`$ | `DiscountRate` over $`\mathcal{R}`$ — the region's discount rate |
| $`\mathrm{DiscountRateIdv}`$ | `DiscountRateIdv` over $`\mathcal{R} \times \mathcal{C}`$ — the technology's own discount rate, which only its capital recovery factor reads; DiscountRate where the data gives none |
| $`\mathrm{DiscountRateStorage}`$ | `DiscountRateStorage` over $`\mathcal{R} \times \mathcal{T}`$ — the discount rate of a storage facility |
| $`\mathrm{EmissionActivityRatio}`$ | `EmissionActivityRatio` over $`\mathcal{E} \times \mathcal{M} \times \mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — emission released per unit of activity in a mode |
| $`\mathrm{EmissionsPenalty}`$ | `EmissionsPenalty` over $`\mathcal{E} \times \mathcal{R} \times \mathcal{Y}`$ — the cost of one unit of emission |
| $`\mathrm{FixedCost}`$ | `FixedCost` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the annual cost of one unit of installed capacity |
| $`\mathrm{InputActivityRatio}`$ | `InputActivityRatio` over $`\mathcal{F} \times \mathcal{M} \times \mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — fuel used per unit of activity in a mode |
| $`\mathrm{MinStorageCharge}`$ | `MinStorageCharge` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the lowest storage level, as a share of the storage's capacity |
| $`\mathrm{ModelPeriodEmissionLimit}`$ | `ModelPeriodEmissionLimit` over $`\mathcal{E} \times \mathcal{R}`$ — the most emission the model period may release; -1 for no limit |
| $`\mathrm{ModelPeriodExogenousEmission}`$ | `ModelPeriodExogenousEmission` over $`\mathcal{E} \times \mathcal{R}`$ — emission released over the model period by anything outside the model |
| $`\mathrm{OperationalLife}`$ | `OperationalLife` over $`\mathcal{R} \times \mathcal{C}`$ — the years a unit of new capacity stays in service |
| $`\mathrm{OperationalLifeStorage}`$ | `OperationalLifeStorage` over $`\mathcal{R} \times \mathcal{T}`$ — the years new storage capacity stays in service |
| $`\mathrm{OutputActivityRatio}`$ | `OutputActivityRatio` over $`\mathcal{F} \times \mathcal{M} \times \mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — fuel produced per unit of activity in a mode |
| $`\mathrm{REMinProductionTarget}`$ | `REMinProductionTarget` over $`\mathcal{R} \times \mathcal{Y}`$ — the least share of target-fuel production that has to be renewable |
| $`\mathrm{RETagFuel}`$ | `RETagFuel` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{Y}`$ — one where the fuel counts towards the renewable target, zero elsewhere |
| $`\mathrm{RETagTechnology}`$ | `RETagTechnology` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — one where the technology is renewable, zero elsewhere |
| $`\mathrm{ReserveMargin}`$ | `ReserveMargin` over $`\mathcal{R} \times \mathcal{Y}`$ — the capacity that has to stand behind peak production, as a multiple of it |
| $`\mathrm{ReserveMarginTagFuel}`$ | `ReserveMarginTagFuel` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{Y}`$ — one where production of the fuel needs a reserve margin, zero elsewhere |
| $`\mathrm{ReserveMarginTagTechnology}`$ | `ReserveMarginTagTechnology` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the share of a technology's capacity that counts towards the reserve margin |
| $`\mathrm{ResidualCapacity}`$ | `ResidualCapacity` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — capacity already installed before the model period, still in service |
| $`\mathrm{ResidualStorageCapacity}`$ | `ResidualStorageCapacity` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — storage capacity already installed before the model period |
| $`\mathrm{SpecifiedAnnualDemand}`$ | `SpecifiedAnnualDemand` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{Y}`$ — the annual demand for a fuel that has to be met in every time slice |
| $`\mathrm{SpecifiedDemandProfile}`$ | `SpecifiedDemandProfile` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{I} \times \mathcal{Y}`$ — the share of the annual specified demand falling in each time slice |
| $`\mathrm{StorageLevelStart}`$ | `StorageLevelStart` over $`\mathcal{R} \times \mathcal{T}`$ — the storage level at the start of the first year |
| $`\mathrm{StorageMaxChargeRate}`$ | `StorageMaxChargeRate` over $`\mathcal{R} \times \mathcal{T}`$ — the highest rate the storage charges at |
| $`\mathrm{StorageMaxDischargeRate}`$ | `StorageMaxDischargeRate` over $`\mathcal{R} \times \mathcal{T}`$ — the highest rate the storage discharges at |
| $`\mathrm{TechnologyFromStorage}`$ | `TechnologyFromStorage` over $`\mathcal{M} \times \mathcal{R} \times \mathcal{T} \times \mathcal{C}`$ — the share of a technology's activity in a mode that discharges the storage |
| $`\mathrm{TechnologyToStorage}`$ | `TechnologyToStorage` over $`\mathcal{M} \times \mathcal{R} \times \mathcal{T} \times \mathcal{C}`$ — the share of a technology's activity in a mode that charges the storage |
| $`\mathrm{TotalAnnualMaxCapacity}`$ | `TotalAnnualMaxCapacity` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the most capacity a technology may have in a year; -1 for no limit |
| $`\mathrm{TotalAnnualMaxCapacityInvestment}`$ | `TotalAnnualMaxCapacityInvestment` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the most new capacity a technology may gain in a year; -1 for no limit |
| $`\mathrm{TotalAnnualMinCapacity}`$ | `TotalAnnualMinCapacity` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the least capacity a technology must have in a year |
| $`\mathrm{TotalAnnualMinCapacityInvestment}`$ | `TotalAnnualMinCapacityInvestment` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the least new capacity a technology must gain in a year |
| $`\mathrm{TotalTechnologyAnnualActivityLowerLimit}`$ | `TotalTechnologyAnnualActivityLowerLimit` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the least activity a technology must have in a year |
| $`\mathrm{TotalTechnologyAnnualActivityUpperLimit}`$ | `TotalTechnologyAnnualActivityUpperLimit` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the most activity a technology may have in a year; -1 for no limit |
| $`\mathrm{TotalTechnologyModelPeriodActivityLowerLimit}`$ | `TotalTechnologyModelPeriodActivityLowerLimit` over $`\mathcal{R} \times \mathcal{C}`$ — the least activity a technology must have over the model period |
| $`\mathrm{TotalTechnologyModelPeriodActivityUpperLimit}`$ | `TotalTechnologyModelPeriodActivityUpperLimit` over $`\mathcal{R} \times \mathcal{C}`$ — the most activity a technology may have over the model period; -1 for no limit |
| $`\mathrm{TradeRoute}`$ | `TradeRoute` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{Y} \times \mathcal{G}`$ — one where fuel may be traded from the region to the other, zero elsewhere |
| $`\mathrm{VariableCost}`$ | `VariableCost` over $`\mathcal{M} \times \mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the cost of one unit of activity in a mode |
| $`\mathrm{YearSplit}`$ | `YearSplit` over $`\mathcal{I} \times \mathcal{Y}`$ — the fraction of a year each time slice stands for |
| $`\mathrm{YearsSinceStart}`$ | `YearsSinceStart` over $`\mathcal{Y}`$ — years from the first year of the model period to this one, `y - min(YEAR)`, data prep |
| $`\mathrm{YearsUntilEnd}`$ | `YearsUntilEnd` over $`\mathcal{Y}`$ — years from this one to the end of the model period, this year included, `max(YEAR) - y + 1`, data prep. `YearsSinceStart + YearsUntilEnd` is the length of the model period in every year |

#### Variables

| Symbol | Meaning |
|---|---|
| $`\mathit{AccumulatedNewCapacity}`$ | `AccumulatedNewCapacity` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — new capacity built in the model period and still in service |
| $`\mathit{AccumulatedNewStorageCapacity}`$ | `AccumulatedNewStorageCapacity` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — new storage capacity built in the model period and still in service |
| $`\mathit{AnnualEmissions}`$ | `AnnualEmissions` over $`\mathcal{E} \times \mathcal{R} \times \mathcal{Y}`$ — the emission the region releases over the year |
| $`\mathit{AnnualFixedOperatingCost}`$ | `AnnualFixedOperatingCost` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the undiscounted fixed operating cost of the year |
| $`\mathit{AnnualTechnologyEmission}`$ | `AnnualTechnologyEmission` over $`\mathcal{E} \times \mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the emission a technology releases over the year |
| $`\mathit{AnnualTechnologyEmissionByMode}`$ | `AnnualTechnologyEmissionByMode` over $`\mathcal{E} \times \mathcal{M} \times \mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the emission a technology releases in a mode over the year |
| $`\mathit{AnnualTechnologyEmissionPenaltyByEmission}`$ | `AnnualTechnologyEmissionPenaltyByEmission` over $`\mathcal{E} \times \mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the undiscounted penalty on one emission of a technology in the year |
| $`\mathit{AnnualTechnologyEmissionsPenalty}`$ | `AnnualTechnologyEmissionsPenalty` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the undiscounted penalty on every emission of a technology in the year |
| $`\mathit{AnnualVariableOperatingCost}`$ | `AnnualVariableOperatingCost` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the undiscounted variable operating cost of the year |
| $`\mathit{CapitalInvestment}`$ | `CapitalInvestment` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the undiscounted cost of the capacity built in the year |
| $`\mathit{CapitalInvestmentStorage}`$ | `CapitalInvestmentStorage` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the undiscounted cost of the storage capacity built in the year |
| $`\mathit{Demand}`$ | `Demand` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{I} \times \mathcal{Y}`$ — the fuel demanded in a time slice |
| $`\mathit{DemandNeedingReserveMargin}`$ | `DemandNeedingReserveMargin` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{Y}`$ — the rate of production that needs a reserve margin, in a time slice |
| $`\mathit{DiscountedCapitalInvestment}`$ | `DiscountedCapitalInvestment` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the cost of the capacity built in the year, discounted to the first year |
| $`\mathit{DiscountedCapitalInvestmentStorage}`$ | `DiscountedCapitalInvestmentStorage` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the cost of the storage capacity built in the year, discounted to the first year |
| $`\mathit{DiscountedOperatingCost}`$ | `DiscountedOperatingCost` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the operating cost of the year, discounted to the first year from mid-year |
| $`\mathit{DiscountedSalvageValue}`$ | `DiscountedSalvageValue` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the salvage value, discounted to the first year |
| $`\mathit{DiscountedSalvageValueStorage}`$ | `DiscountedSalvageValueStorage` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the salvage value of the storage, discounted to the first year |
| $`\mathit{DiscountedTechnologyEmissionsPenalty}`$ | `DiscountedTechnologyEmissionsPenalty` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the emissions penalty of the year, discounted to the first year from mid-year |
| $`\mathit{ModelPeriodCostByRegion}`$ | `ModelPeriodCostByRegion` over $`\mathcal{R}`$ — every discounted cost of the region over the model period |
| $`\mathit{ModelPeriodEmissions}`$ | `ModelPeriodEmissions` over $`\mathcal{E} \times \mathcal{R}`$ — the emission the region releases over the model period, exogenous emission included |
| $`\mathit{NetChargeWithinDay}`$ | `NetChargeWithinDay` over $`\mathcal{D} \times \mathcal{A} \times \mathcal{R} \times \mathcal{S} \times \mathcal{T} \times \mathcal{Y}`$ — the net charge into the storage in a daily time bracket, over one day |
| $`\mathit{NetChargeWithinYear}`$ | `NetChargeWithinYear` over $`\mathcal{D} \times \mathcal{A} \times \mathcal{R} \times \mathcal{S} \times \mathcal{T} \times \mathcal{Y}`$ — the net charge into the storage in a daily time bracket, over the year |
| $`\mathit{NewCapacity}`$ | `NewCapacity` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — capacity built in the year |
| $`\mathit{NewStorageCapacity}`$ | `NewStorageCapacity` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — storage capacity built in the year |
| $`\mathit{NumberOfNewTechnologyUnits}`$ | `NumberOfNewTechnologyUnits` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — how many whole units are built in the year; it exists only where capacity comes in units, since nothing reads it anywhere else |
| $`\mathit{OperatingCost}`$ | `OperatingCost` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the undiscounted fixed and variable operating cost of the year |
| $`\mathit{Production}`$ | `Production` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{I} \times \mathcal{Y}`$ — the fuel produced in a time slice |
| $`\mathit{ProductionAnnual}`$ | `ProductionAnnual` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{Y}`$ — the fuel produced over the year |
| $`\mathit{ProductionByTechnology}`$ | `ProductionByTechnology` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{C} \times \mathcal{I} \times \mathcal{Y}`$ — the fuel a technology produces in a time slice |
| $`\mathit{ProductionByTechnologyAnnual}`$ | `ProductionByTechnologyAnnual` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the fuel a technology produces over the year |
| $`\mathit{RETotalProductionOfTargetFuelAnnual}`$ | `RETotalProductionOfTargetFuelAnnual` over $`\mathcal{R} \times \mathcal{Y}`$ — the production of the fuels the renewable target counts, over the year |
| $`\mathit{RateOfActivity}`$ | `RateOfActivity` over $`\mathcal{M} \times \mathcal{R} \times \mathcal{C} \times \mathcal{I} \times \mathcal{Y}`$ — the rate a technology runs at in a mode, in a time slice |
| $`\mathit{RateOfDemand}`$ | `RateOfDemand` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{I} \times \mathcal{Y}`$ — the rate a fuel is demanded at in a time slice |
| $`\mathit{RateOfProduction}`$ | `RateOfProduction` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{I} \times \mathcal{Y}`$ — the rate a fuel is produced at, over every technology |
| $`\mathit{RateOfProductionByTechnology}`$ | `RateOfProductionByTechnology` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{C} \times \mathcal{I} \times \mathcal{Y}`$ — the rate a technology produces a fuel at, over every mode |
| $`\mathit{RateOfProductionByTechnologyByMode}`$ | `RateOfProductionByTechnologyByMode` over $`\mathcal{F} \times \mathcal{M} \times \mathcal{R} \times \mathcal{C} \times \mathcal{I} \times \mathcal{Y}`$ — the rate a technology produces a fuel at in a mode; it exists only where the mode produces the fuel, which is where MathProg's sum over modes reads it |
| $`\mathit{RateOfStorageCharge}`$ | `RateOfStorageCharge` over $`\mathcal{D} \times \mathcal{A} \times \mathcal{R} \times \mathcal{S} \times \mathcal{T} \times \mathcal{Y}`$ — the rate the storage charges at in a daily time bracket |
| $`\mathit{RateOfStorageDischarge}`$ | `RateOfStorageDischarge` over $`\mathcal{D} \times \mathcal{A} \times \mathcal{R} \times \mathcal{S} \times \mathcal{T} \times \mathcal{Y}`$ — the rate the storage discharges at in a daily time bracket |
| $`\mathit{RateOfTotalActivity}`$ | `RateOfTotalActivity` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{I} \times \mathcal{Y}`$ — the rate a technology runs at in a time slice, over every mode |
| $`\mathit{RateOfUse}`$ | `RateOfUse` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{I} \times \mathcal{Y}`$ — the rate a fuel is used at, over every technology |
| $`\mathit{RateOfUseByTechnology}`$ | `RateOfUseByTechnology` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{C} \times \mathcal{I} \times \mathcal{Y}`$ — the rate a technology uses a fuel at, over every mode |
| $`\mathit{RateOfUseByTechnologyByMode}`$ | `RateOfUseByTechnologyByMode` over $`\mathcal{F} \times \mathcal{M} \times \mathcal{R} \times \mathcal{C} \times \mathcal{I} \times \mathcal{Y}`$ — the rate a technology uses a fuel at in a mode; it exists only where the mode uses the fuel, which is where MathProg's sum over modes reads it |
| $`\mathit{SalvageValue}`$ | `SalvageValue` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — what the capacity built in the year is still worth at the end of the model period |
| $`\mathit{SalvageValueStorage}`$ | `SalvageValueStorage` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — what the storage capacity built in the year is still worth at the end of the model period |
| $`\mathit{StorageLevelDayTypeFinish}`$ | `StorageLevelDayTypeFinish` over $`\mathcal{A} \times \mathcal{R} \times \mathcal{S} \times \mathcal{T} \times \mathcal{Y}`$ — the storage level at the end of the last day of the day type |
| $`\mathit{StorageLevelDayTypeStart}`$ | `StorageLevelDayTypeStart` over $`\mathcal{A} \times \mathcal{R} \times \mathcal{S} \times \mathcal{T} \times \mathcal{Y}`$ — the storage level at the start of the first day of the day type |
| $`\mathit{StorageLevelSeasonStart}`$ | `StorageLevelSeasonStart` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{T} \times \mathcal{Y}`$ — the storage level at the start of the season |
| $`\mathit{StorageLevelYearFinish}`$ | `StorageLevelYearFinish` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the storage level at the end of the year |
| $`\mathit{StorageLevelYearStart}`$ | `StorageLevelYearStart` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the storage level at the start of the year |
| $`\mathit{StorageLowerLimit}`$ | `StorageLowerLimit` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the lowest level the storage may hold |
| $`\mathit{StorageUpperLimit}`$ | `StorageUpperLimit` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the highest level the storage may hold, its capacity |
| $`\mathit{TotalAnnualTechnologyActivityByMode}`$ | `TotalAnnualTechnologyActivityByMode` over $`\mathcal{M} \times \mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — a technology's activity in a mode over the year |
| $`\mathit{TotalCapacityAnnual}`$ | `TotalCapacityAnnual` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — all capacity in service in the year |
| $`\mathit{TotalCapacityInReserveMargin}`$ | `TotalCapacityInReserveMargin` over $`\mathcal{R} \times \mathcal{Y}`$ — the capacity that counts towards the reserve margin, in activity units |
| $`\mathit{TotalDiscountedCost}`$ | `TotalDiscountedCost` over $`\mathcal{R} \times \mathcal{Y}`$ — every discounted cost of the region in the year |
| $`\mathit{TotalDiscountedCostByTechnology}`$ | `TotalDiscountedCostByTechnology` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — every discounted cost of a technology in the year, less its discounted salvage value |
| $`\mathit{TotalDiscountedStorageCost}`$ | `TotalDiscountedStorageCost` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the discounted cost of the storage, less its discounted salvage value |
| $`\mathit{TotalREProductionAnnual}`$ | `TotalREProductionAnnual` over $`\mathcal{R} \times \mathcal{Y}`$ — the fuel renewable technologies produce over the year |
| $`\mathit{TotalTechnologyAnnualActivity}`$ | `TotalTechnologyAnnualActivity` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — a technology's activity over the year |
| $`\mathit{TotalTechnologyModelPeriodActivity}`$ | `TotalTechnologyModelPeriodActivity` over $`\mathcal{R} \times \mathcal{C}`$ — a technology's activity over the model period |
| $`\mathit{Trade}`$ | `Trade` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{I} \times \mathcal{Y} \times \mathcal{G}`$ — the fuel sent from the region to the other in a time slice; negative where it is received |
| $`\mathit{TradeAnnual}`$ | `TradeAnnual` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{Y} \times \mathcal{G}`$ — the fuel sent from the region to the other over the year |
| $`\mathit{Use}`$ | `Use` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{I} \times \mathcal{Y}`$ — the fuel used in a time slice |
| $`\mathit{UseAnnual}`$ | `UseAnnual` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{Y}`$ — the fuel used over the year |
| $`\mathit{UseByTechnology}`$ | `UseByTechnology` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{C} \times \mathcal{I} \times \mathcal{Y}`$ — the fuel a technology uses in a time slice |
| $`\mathit{UseByTechnologyAnnual}`$ | `UseByTechnologyAnnual` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the fuel a technology uses over the year |

#### Definitions

| Symbol | Meaning |
|---|---|
| $`\mathrm{CapitalRecoveryFactor}`$ | `CapitalRecoveryFactor` over $`\mathcal{R} \times \mathcal{C}`$ — the share of a technology's capital cost paid each year over its operational life, at its own discount rate DiscountRateIdv |
| $`\mathrm{DiscountFactor}`$ | `DiscountFactor` over $`\mathcal{R} \times \mathcal{Y}`$ — what one unit of cost at the start of the year is worth in the first year |
| $`\mathrm{DiscountFactorMid}`$ | `DiscountFactorMid` over $`\mathcal{R} \times \mathcal{Y}`$ — what one unit of cost in the middle of the year is worth in the first year |
| $`\mathrm{DiscountFactorMidStorage}`$ | `DiscountFactorMidStorage` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — what one unit of storage cost in the middle of the year is worth in the first year; declared by OSeMOSYS and read by none of its constraints |
| $`\mathrm{DiscountFactorStorage}`$ | `DiscountFactorStorage` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — what one unit of storage cost at the start of the year is worth in the first year |
| $`\mathit{DiscountedCostByRegion}`$ | `DiscountedCostByRegion` over $`\mathcal{R} \times \mathcal{Y}`$ — the discounted cost of every technology in the region in the year, with every cost another fragment adds to it |
| $`\mathit{DiscountedCostByTechnology}`$ | `DiscountedCostByTechnology` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the discounted cost of a technology in the year, less its discounted salvage value, with every cost another fragment adds to it |
| $`\mathit{DiscountedCostOfEmissionsPenalty}`$ | `DiscountedCostOfEmissionsPenalty` over $`\mathcal{R} \times \mathcal{C} \times \mathcal{Y}`$ — the discounted emissions penalty of a technology, a cost of the year |
| $`\mathit{DiscountedCostOfStorage}`$ | `DiscountedCostOfStorage` over $`\mathcal{R} \times \mathcal{Y}`$ — the discounted cost of every storage facility in the region in the year |
| $`\mathit{OutflowAnnual}`$ | `OutflowAnnual` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{Y}`$ — the fuel production has to cover over the year, use and accumulated demand, with every outflow another fragment adds to it |
| $`\mathit{OutflowAnnualOfTrade}`$ | `OutflowAnnualOfTrade` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{Y}`$ — the fuel the region sends to other regions over the year, less what it receives |
| $`\mathit{OutflowEachTS}`$ | `OutflowEachTS` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{I} \times \mathcal{Y}`$ — the fuel production has to cover in a time slice, demand and use, with every outflow another fragment adds to it |
| $`\mathit{OutflowEachTSOfTrade}`$ | `OutflowEachTSOfTrade` over $`\mathcal{F} \times \mathcal{R} \times \mathcal{I} \times \mathcal{Y}`$ — the fuel the region sends to other regions in a time slice, less what it receives |
| $`\mathrm{PvAnnuity}`$ | `PvAnnuity` over $`\mathcal{R} \times \mathcal{C}`$ — the present value of an annuity over a technology's operational life |
| $`\mathit{StorageLevelDayTypeFinishCarried}`$ | `StorageLevelDayTypeFinishCarried` over $`\mathcal{A} \times \mathcal{R} \times \mathcal{S} \times \mathcal{T} \times \mathcal{Y}`$ — the storage level a day type ends with — where the year ends after the last day type of the last season, where the next season starts after the last day type of any other, and otherwise the next day type's finish less what that day type charges |
| $`\mathit{StorageLevelDayTypeStartCarried}`$ | `StorageLevelDayTypeStartCarried` over $`\mathcal{A} \times \mathcal{R} \times \mathcal{S} \times \mathcal{T} \times \mathcal{Y}`$ — the storage level a day type starts with — where the season starts, or where the previous day type ended |
| $`\mathit{StorageLevelSeasonStartCarried}`$ | `StorageLevelSeasonStartCarried` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{T} \times \mathcal{Y}`$ — the storage level a season starts with — where the year starts, or where the previous season ended |
| $`\mathit{StorageLevelYearFinishCarried}`$ | `StorageLevelYearFinishCarried` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the storage level a year ends with — where the next year starts, or the last year's own balance |
| $`\mathit{StorageLevelYearStartCarried}`$ | `StorageLevelYearStartCarried` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the storage level a year starts with — the initial level, or where the previous year ended |

#### Notation

| Symbol | Meaning |
|---|---|
| $`\mathrm{pos}(t)`$ | `position()` — the position of $`t`$, counted from $`0`$; $`t`$ is the label |
| $`\lvert \mathcal{T} \rvert`$ | the size of $`\mathcal{T}`$; $`\lvert \mathcal{T} \rvert - 1`$ is the last position |

#### Variable domains

**`AccumulatedNewCapacity`**

```math
\mathit{AccumulatedNewCapacity}_{r,c,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`AccumulatedNewStorageCapacity`**

```math
\mathit{AccumulatedNewStorageCapacity}_{r,t,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`AnnualEmissions`**

```math
\mathit{AnnualEmissions}_{e,r,y} \ge 0 \qquad \forall\, e \in \mathcal{E},\ r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`AnnualFixedOperatingCost`**

```math
\mathit{AnnualFixedOperatingCost}_{r,c,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`AnnualTechnologyEmission`**

```math
\mathit{AnnualTechnologyEmission}_{e,r,c,y} \ge 0 \qquad \forall\, e \in \mathcal{E},\ r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`AnnualTechnologyEmissionByMode`**

```math
\mathit{AnnualTechnologyEmissionByMode}_{e,m,r,c,y} \ge 0 \qquad \forall\, e \in \mathcal{E},\ m \in \mathcal{M},\ r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`AnnualTechnologyEmissionPenaltyByEmission`**

```math
\mathit{AnnualTechnologyEmissionPenaltyByEmission}_{e,r,c,y} \ge 0 \qquad \forall\, e \in \mathcal{E},\ r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`AnnualTechnologyEmissionsPenalty`**

```math
\mathit{AnnualTechnologyEmissionsPenalty}_{r,c,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`AnnualVariableOperatingCost`**

```math
\mathit{AnnualVariableOperatingCost}_{r,c,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`CapitalInvestment`**

```math
\mathit{CapitalInvestment}_{r,c,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`CapitalInvestmentStorage`**

```math
\mathit{CapitalInvestmentStorage}_{r,t,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`Demand`**

```math
\mathit{Demand}_{f,r,i,y} \ge 0 \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`DemandNeedingReserveMargin`**

```math
\mathit{DemandNeedingReserveMargin}_{r,i,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`DiscountedCapitalInvestment`**

```math
\mathit{DiscountedCapitalInvestment}_{r,c,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`DiscountedCapitalInvestmentStorage`**

```math
\mathit{DiscountedCapitalInvestmentStorage}_{r,t,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`DiscountedOperatingCost`**

```math
\mathit{DiscountedOperatingCost}_{r,c,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`DiscountedSalvageValue`**

```math
\mathit{DiscountedSalvageValue}_{r,c,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`DiscountedSalvageValueStorage`**

```math
\mathit{DiscountedSalvageValueStorage}_{r,t,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`DiscountedTechnologyEmissionsPenalty`**

```math
\mathit{DiscountedTechnologyEmissionsPenalty}_{r,c,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`ModelPeriodCostByRegion`**

```math
\mathit{ModelPeriodCostByRegion}_{r} \ge 0 \qquad \forall\, r \in \mathcal{R}
```

**`ModelPeriodEmissions`**

```math
\mathit{ModelPeriodEmissions}_{e,r} \ge 0 \qquad \forall\, e \in \mathcal{E},\ r \in \mathcal{R}
```

**`NetChargeWithinDay`**

```math
\mathit{NetChargeWithinDay}_{d,a,r,s,t,y} \in \mathbb{R} \qquad \forall\, d \in \mathcal{D},\ a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`NetChargeWithinYear`**

```math
\mathit{NetChargeWithinYear}_{d,a,r,s,t,y} \in \mathbb{R} \qquad \forall\, d \in \mathcal{D},\ a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`NewCapacity`**

```math
\mathit{NewCapacity}_{r,c,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`NewStorageCapacity`**

```math
\mathit{NewStorageCapacity}_{r,t,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`NumberOfNewTechnologyUnits`**

```math
\mathit{NumberOfNewTechnologyUnits}_{r,c,y} \ge 0, \mathit{NumberOfNewTechnologyUnits}_{r,c,y} \in \mathbb{Z} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y} \,:\, \mathrm{CapacityOfOneTechnologyUnit}_{r,c,y} \neq 0
```

**`OperatingCost`**

```math
\mathit{OperatingCost}_{r,c,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`Production`**

```math
\mathit{Production}_{f,r,i,y} \ge 0 \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`ProductionAnnual`**

```math
\mathit{ProductionAnnual}_{f,r,y} \ge 0 \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`ProductionByTechnology`**

```math
\mathit{ProductionByTechnology}_{f,r,c,i,y} \ge 0 \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ c \in \mathcal{C},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`ProductionByTechnologyAnnual`**

```math
\mathit{ProductionByTechnologyAnnual}_{f,r,c,y} \ge 0 \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`RETotalProductionOfTargetFuelAnnual`**

```math
\mathit{RETotalProductionOfTargetFuelAnnual}_{r,y} \in \mathbb{R} \qquad \forall\, r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`RateOfActivity`**

```math
\mathit{RateOfActivity}_{m,r,c,i,y} \ge 0 \qquad \forall\, m \in \mathcal{M},\ r \in \mathcal{R},\ c \in \mathcal{C},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`RateOfDemand`**

```math
\mathit{RateOfDemand}_{f,r,i,y} \ge 0 \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`RateOfProduction`**

```math
\mathit{RateOfProduction}_{f,r,i,y} \ge 0 \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`RateOfProductionByTechnology`**

```math
\mathit{RateOfProductionByTechnology}_{f,r,c,i,y} \ge 0 \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ c \in \mathcal{C},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`RateOfProductionByTechnologyByMode`**

```math
\mathit{RateOfProductionByTechnologyByMode}_{f,m,r,c,i,y} \ge 0 \qquad \forall\, f \in \mathcal{F},\ m \in \mathcal{M},\ r \in \mathcal{R},\ c \in \mathcal{C},\ i \in \mathcal{I},\ y \in \mathcal{Y} \,:\, \mathrm{OutputActivityRatio}_{f,m,r,c,y} \neq 0
```

**`RateOfStorageCharge`**

```math
\mathit{RateOfStorageCharge}_{d,a,r,s,t,y} \in \mathbb{R} \qquad \forall\, d \in \mathcal{D},\ a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`RateOfStorageDischarge`**

```math
\mathit{RateOfStorageDischarge}_{d,a,r,s,t,y} \in \mathbb{R} \qquad \forall\, d \in \mathcal{D},\ a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`RateOfTotalActivity`**

```math
\mathit{RateOfTotalActivity}_{r,c,i,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`RateOfUse`**

```math
\mathit{RateOfUse}_{f,r,i,y} \ge 0 \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`RateOfUseByTechnology`**

```math
\mathit{RateOfUseByTechnology}_{f,r,c,i,y} \ge 0 \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ c \in \mathcal{C},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`RateOfUseByTechnologyByMode`**

```math
\mathit{RateOfUseByTechnologyByMode}_{f,m,r,c,i,y} \ge 0 \qquad \forall\, f \in \mathcal{F},\ m \in \mathcal{M},\ r \in \mathcal{R},\ c \in \mathcal{C},\ i \in \mathcal{I},\ y \in \mathcal{Y} \,:\, \mathrm{InputActivityRatio}_{f,m,r,c,y} \neq 0
```

**`SalvageValue`**

```math
\mathit{SalvageValue}_{r,c,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`SalvageValueStorage`**

```math
\mathit{SalvageValueStorage}_{r,t,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`StorageLevelDayTypeFinish`**

```math
\mathit{StorageLevelDayTypeFinish}_{a,r,s,t,y} \ge 0 \qquad \forall\, a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`StorageLevelDayTypeStart`**

```math
\mathit{StorageLevelDayTypeStart}_{a,r,s,t,y} \ge 0 \qquad \forall\, a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`StorageLevelSeasonStart`**

```math
\mathit{StorageLevelSeasonStart}_{r,s,t,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`StorageLevelYearFinish`**

```math
\mathit{StorageLevelYearFinish}_{r,t,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`StorageLevelYearStart`**

```math
\mathit{StorageLevelYearStart}_{r,t,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`StorageLowerLimit`**

```math
\mathit{StorageLowerLimit}_{r,t,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`StorageUpperLimit`**

```math
\mathit{StorageUpperLimit}_{r,t,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`TotalAnnualTechnologyActivityByMode`**

```math
\mathit{TotalAnnualTechnologyActivityByMode}_{m,r,c,y} \ge 0 \qquad \forall\, m \in \mathcal{M},\ r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`TotalCapacityAnnual`**

```math
\mathit{TotalCapacityAnnual}_{r,c,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`TotalCapacityInReserveMargin`**

```math
\mathit{TotalCapacityInReserveMargin}_{r,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`TotalDiscountedCost`**

```math
\mathit{TotalDiscountedCost}_{r,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`TotalDiscountedCostByTechnology`**

```math
\mathit{TotalDiscountedCostByTechnology}_{r,c,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`TotalDiscountedStorageCost`**

```math
\mathit{TotalDiscountedStorageCost}_{r,t,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`TotalREProductionAnnual`**

```math
\mathit{TotalREProductionAnnual}_{r,y} \in \mathbb{R} \qquad \forall\, r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`TotalTechnologyAnnualActivity`**

```math
\mathit{TotalTechnologyAnnualActivity}_{r,c,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`TotalTechnologyModelPeriodActivity`**

```math
\mathit{TotalTechnologyModelPeriodActivity}_{r,c} \in \mathbb{R} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C}
```

**`Trade`**

```math
\mathit{Trade}_{f,r,i,y,g} \in \mathbb{R} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y},\ g \in \mathcal{G}
```

**`TradeAnnual`**

```math
\mathit{TradeAnnual}_{f,r,y,g} \in \mathbb{R} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ y \in \mathcal{Y},\ g \in \mathcal{G}
```

**`Use`**

```math
\mathit{Use}_{f,r,i,y} \ge 0 \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`UseAnnual`**

```math
\mathit{UseAnnual}_{f,r,y} \ge 0 \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`UseByTechnology`**

```math
\mathit{UseByTechnology}_{f,r,c,i,y} \ge 0 \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ c \in \mathcal{C},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`UseByTechnologyAnnual`**

```math
\mathit{UseByTechnologyAnnual}_{f,r,c,y} \ge 0 \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

#### Definitions

**`CapitalRecoveryFactor`**

```math
\mathrm{CapitalRecoveryFactor}_{r,c} = \frac{1 - \left( 1 + \mathrm{DiscountRateIdv}_{r,c} \right)^{-1}}{1 - \left( 1 + \mathrm{DiscountRateIdv}_{r,c} \right)^{-\mathrm{OperationalLife}_{r,c}}} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C}
```

**`DiscountFactor`**

```math
\mathrm{DiscountFactor}_{r,y} = \left( 1 + \mathrm{DiscountRate}_{r} \right)^{\mathrm{YearsSinceStart}_{y}} \qquad \forall\, r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`DiscountFactorMid`**

```math
\mathrm{DiscountFactorMid}_{r,y} = \left( 1 + \mathrm{DiscountRate}_{r} \right)^{\mathrm{YearsSinceStart}_{y} + 0.5} \qquad \forall\, r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`DiscountFactorMidStorage`**

```math
\mathrm{DiscountFactorMidStorage}_{r,t,y} = \left( 1 + \mathrm{DiscountRateStorage}_{r,t} \right)^{\mathrm{YearsSinceStart}_{y} + 0.5} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`DiscountFactorStorage`**

```math
\mathrm{DiscountFactorStorage}_{r,t,y} = \left( 1 + \mathrm{DiscountRateStorage}_{r,t} \right)^{\mathrm{YearsSinceStart}_{y}} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`DiscountedCostByRegion`**

```math
\mathit{DiscountedCostByRegion}_{r,y} = \sum_{c \in \mathcal{C}} \mathit{TotalDiscountedCostByTechnology}_{r,c,y} + \mathit{DiscountedCostOfStorage}_{r,y} \qquad \forall\, r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`DiscountedCostByTechnology`**

```math
\mathit{DiscountedCostByTechnology}_{r,c,y} = \mathit{DiscountedOperatingCost}_{r,c,y} + \mathit{DiscountedCapitalInvestment}_{r,c,y} - \mathit{DiscountedSalvageValue}_{r,c,y} + \mathit{DiscountedCostOfEmissionsPenalty}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`DiscountedCostOfEmissionsPenalty`**

```math
\mathit{DiscountedCostOfEmissionsPenalty}_{r,c,y} = \mathit{DiscountedTechnologyEmissionsPenalty}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`DiscountedCostOfStorage`**

```math
\mathit{DiscountedCostOfStorage}_{r,y} = \sum_{t \in \mathcal{T}} \mathit{TotalDiscountedStorageCost}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`OutflowAnnual`**

```math
\mathit{OutflowAnnual}_{f,r,y} = \mathit{UseAnnual}_{f,r,y} + \mathrm{AccumulatedAnnualDemand}_{f,r,y} + \mathit{OutflowAnnualOfTrade}_{f,r,y} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`OutflowAnnualOfTrade`**

```math
\mathit{OutflowAnnualOfTrade}_{f,r,y} = \sum_{g \in \mathcal{G}} \mathit{TradeAnnual}_{f,r,y,g} \cdot \mathrm{TradeRoute}_{f,r,y,g} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`OutflowEachTS`**

```math
\mathit{OutflowEachTS}_{f,r,i,y} = \mathit{Demand}_{f,r,i,y} + \mathit{Use}_{f,r,i,y} + \mathit{OutflowEachTSOfTrade}_{f,r,i,y} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`OutflowEachTSOfTrade`**

```math
\mathit{OutflowEachTSOfTrade}_{f,r,i,y} = \sum_{g \in \mathcal{G}} \mathit{Trade}_{f,r,i,y,g} \cdot \mathrm{TradeRoute}_{f,r,y,g} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`PvAnnuity`**

```math
\mathrm{PvAnnuity}_{r,c} = \frac{\left( 1 - \left( 1 + \mathrm{DiscountRate}_{r} \right)^{-\mathrm{OperationalLife}_{r,c}} \right) \cdot \left( 1 + \mathrm{DiscountRate}_{r} \right)}{\mathrm{DiscountRate}_{r}} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C}
```

**`StorageLevelDayTypeFinishCarried`**

```math
\mathit{StorageLevelDayTypeFinishCarried}_{a,r,s,t,y} = \begin{cases} \mathit{StorageLevelYearFinish}_{r,t,y} & \text{if } \mathrm{pos}(s) = \lvert \mathcal{S} \rvert - 1 \wedge \mathrm{pos}(a) = \lvert \mathcal{A} \rvert - 1 \\ \mathit{StorageLevelSeasonStart}_{r,s + 1,t,y} & \text{if } \mathrm{pos}(s) \neq \lvert \mathcal{S} \rvert - 1 \wedge \mathrm{pos}(a) = \lvert \mathcal{A} \rvert - 1 \\ \mathit{StorageLevelDayTypeFinish}_{a + 1,r,s,t,y} - \left( \sum_{d \in \mathcal{D}} \mathit{NetChargeWithinDay}_{d,a + 1,r,s,t,y} \cdot \mathrm{DaysInDayType}_{a + 1,s,y} \right) & \text{otherwise} \end{cases} \qquad \forall\, a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`StorageLevelDayTypeStartCarried`**

```math
\mathit{StorageLevelDayTypeStartCarried}_{a,r,s,t,y} = \begin{cases} \mathit{StorageLevelSeasonStart}_{r,s,t,y} & \text{if } \mathrm{pos}(a) = 0 \\ \mathit{StorageLevelDayTypeStart}_{a - 1,r,s,t,y} + \sum_{d \in \mathcal{D}} \mathit{NetChargeWithinDay}_{d,a - 1,r,s,t,y} \cdot \mathrm{DaysInDayType}_{a - 1,s,y} & \text{otherwise} \end{cases} \qquad \forall\, a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`StorageLevelSeasonStartCarried`**

```math
\mathit{StorageLevelSeasonStartCarried}_{r,s,t,y} = \begin{cases} \mathit{StorageLevelYearStart}_{r,t,y} & \text{if } \mathrm{pos}(s) = 0 \\ \mathit{StorageLevelSeasonStart}_{r,s - 1,t,y} + \sum_{d \in \mathcal{D}} \sum_{a \in \mathcal{A}} \mathit{NetChargeWithinYear}_{d,a,r,s - 1,t,y} & \text{otherwise} \end{cases} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`StorageLevelYearFinishCarried`**

```math
\mathit{StorageLevelYearFinishCarried}_{r,t,y} = \begin{cases} \mathit{StorageLevelYearStart}_{r,t,y} + \sum_{d \in \mathcal{D}} \sum_{a \in \mathcal{A}} \sum_{s \in \mathcal{S}} \mathit{NetChargeWithinYear}_{d,a,r,s,t,y} & \text{if } \mathrm{pos}(y) = \lvert \mathcal{Y} \rvert - 1 \\ \mathit{StorageLevelYearStart}_{r,t,y + 1} & \text{otherwise} \end{cases} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`StorageLevelYearStartCarried`**

```math
\mathit{StorageLevelYearStartCarried}_{r,t,y} = \begin{cases} \mathrm{StorageLevelStart}_{r,t} & \text{if } \mathrm{pos}(y) = 0 \\ \mathit{StorageLevelYearStart}_{r,t,y - 1} + \sum_{d \in \mathcal{D}} \sum_{a \in \mathcal{A}} \sum_{s \in \mathcal{S}} \mathit{NetChargeWithinYear}_{d,a,r,s,t,y - 1} & \text{otherwise} \end{cases} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

#### Objective

```math
\min \sum_{r \in \mathcal{R},\ y \in \mathcal{Y}} \mathit{TotalDiscountedCost}_{r,y}
```

#### Subject to

**`AAC1_TotalAnnualTechnologyActivity`**

```math
\sum_{i \in \mathcal{I}} \mathit{RateOfTotalActivity}_{r,c,i,y} \cdot \mathrm{YearSplit}_{i,y} = \mathit{TotalTechnologyAnnualActivity}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`AAC2_TotalAnnualTechnologyActivityUpperLimit`**

```math
\mathit{TotalTechnologyAnnualActivity}_{r,c,y} \le \mathrm{TotalTechnologyAnnualActivityUpperLimit}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y} \,:\, \mathrm{TotalTechnologyAnnualActivityUpperLimit}_{r,c,y} \neq -1
```

**`AAC3_TotalAnnualTechnologyActivityLowerLimit`**

```math
\mathit{TotalTechnologyAnnualActivity}_{r,c,y} \ge \mathrm{TotalTechnologyAnnualActivityLowerLimit}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y} \,:\, \mathrm{TotalTechnologyAnnualActivityLowerLimit}_{r,c,y} > 0
```

**`Acc1_FuelProductionByTechnology`**

```math
\mathit{RateOfProductionByTechnology}_{f,r,c,i,y} \cdot \mathrm{YearSplit}_{i,y} = \mathit{ProductionByTechnology}_{f,r,c,i,y} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ c \in \mathcal{C},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`Acc2_FuelUseByTechnology`**

```math
\mathit{RateOfUseByTechnology}_{f,r,c,i,y} \cdot \mathrm{YearSplit}_{i,y} = \mathit{UseByTechnology}_{f,r,c,i,y} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ c \in \mathcal{C},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`Acc3_AverageAnnualRateOfActivity`**

```math
\sum_{i \in \mathcal{I}} \mathit{RateOfActivity}_{m,r,c,i,y} \cdot \mathrm{YearSplit}_{i,y} = \mathit{TotalAnnualTechnologyActivityByMode}_{m,r,c,y} \qquad \forall\, m \in \mathcal{M},\ r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`Acc4_ModelPeriodCostByRegion`**

```math
\sum_{y \in \mathcal{Y}} \mathit{TotalDiscountedCost}_{r,y} = \mathit{ModelPeriodCostByRegion}_{r} \qquad \forall\, r \in \mathcal{R}
```

**`CAa1_TotalNewCapacity`**

```math
\mathit{AccumulatedNewCapacity}_{r,c,y} = \sum_{y' \in \mathcal{Y} \,:\, 0 \le y - y' < \mathrm{OperationalLife}} \mathit{NewCapacity}_{r,c,y'} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`CAa2_TotalAnnualCapacity`**

```math
\mathit{AccumulatedNewCapacity}_{r,c,y} + \mathrm{ResidualCapacity}_{r,c,y} = \mathit{TotalCapacityAnnual}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`CAa3_TotalActivityOfEachTechnology`**

```math
\sum_{m \in \mathcal{M}} \mathit{RateOfActivity}_{m,r,c,i,y} = \mathit{RateOfTotalActivity}_{r,c,i,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`CAa4_Constraint_Capacity`**

```math
\mathit{RateOfTotalActivity}_{r,c,i,y} \le \mathit{TotalCapacityAnnual}_{r,c,y} \cdot \mathrm{CapacityFactor}_{r,c,i,y} \cdot \mathrm{CapacityToActivityUnit}_{r,c} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`CAa5_TotalNewCapacity`**

```math
\mathrm{CapacityOfOneTechnologyUnit}_{r,c,y} \cdot \mathit{NumberOfNewTechnologyUnits}_{r,c,y} = \mathit{NewCapacity}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y} \,:\, \mathrm{CapacityOfOneTechnologyUnit}_{r,c,y} \neq 0
```

**`CAb1_PlannedMaintenance`**

```math
\sum_{i \in \mathcal{I}} \mathit{RateOfTotalActivity}_{r,c,i,y} \cdot \mathrm{YearSplit}_{i,y} \le \left( \sum_{i \in \mathcal{I}} \mathit{TotalCapacityAnnual}_{r,c,y} \cdot \mathrm{CapacityFactor}_{r,c,i,y} \cdot \mathrm{YearSplit}_{i,y} \right) \cdot \mathrm{AvailabilityFactor}_{r,c,y} \cdot \mathrm{CapacityToActivityUnit}_{r,c} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y} \,:\, \mathrm{AvailabilityFactor}_{r,c,y} < 1
```

**`CC1_UndiscountedCapitalInvestment`**

```math
\mathrm{CapitalCost}_{r,c,y} \cdot \mathit{NewCapacity}_{r,c,y} \cdot \mathrm{CapitalRecoveryFactor}_{r,c} \cdot \mathrm{PvAnnuity}_{r,c} = \mathit{CapitalInvestment}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`CC2_DiscountingCapitalInvestment`**

```math
\frac{\mathit{CapitalInvestment}_{r,c,y}}{\mathrm{DiscountFactor}_{r,y}} = \mathit{DiscountedCapitalInvestment}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`E1_AnnualEmissionProductionByMode`**

```math
\mathrm{EmissionActivityRatio}_{e,m,r,c,y} \cdot \mathit{TotalAnnualTechnologyActivityByMode}_{m,r,c,y} = \mathit{AnnualTechnologyEmissionByMode}_{e,m,r,c,y} \qquad \forall\, e \in \mathcal{E},\ m \in \mathcal{M},\ r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y} \,:\, \mathrm{EmissionActivityRatio}_{e,m,r,c,y} \neq 0
```

**`E2_AnnualEmissionProduction`**

```math
\sum_{m \in \mathcal{M}} \mathit{AnnualTechnologyEmissionByMode}_{e,m,r,c,y} = \mathit{AnnualTechnologyEmission}_{e,r,c,y} \qquad \forall\, e \in \mathcal{E},\ r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`E3_EmissionsPenaltyByTechAndEmission`**

```math
\mathit{AnnualTechnologyEmission}_{e,r,c,y} \cdot \mathrm{EmissionsPenalty}_{e,r,y} = \mathit{AnnualTechnologyEmissionPenaltyByEmission}_{e,r,c,y} \qquad \forall\, e \in \mathcal{E},\ r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y} \,:\, \mathrm{EmissionsPenalty}_{e,r,y} \neq 0
```

**`E4_EmissionsPenaltyByTechnology`**

```math
\sum_{e \in \mathcal{E}} \mathit{AnnualTechnologyEmissionPenaltyByEmission}_{e,r,c,y} = \mathit{AnnualTechnologyEmissionsPenalty}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`E5_DiscountedEmissionsPenaltyByTechnology`**

```math
\frac{\mathit{AnnualTechnologyEmissionsPenalty}_{r,c,y}}{\left( 1 + \mathrm{DiscountRate}_{r} \right)^{\mathrm{YearsSinceStart}_{y} + 0.5}} = \mathit{DiscountedTechnologyEmissionsPenalty}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`E6_EmissionsAccounting1`**

```math
\sum_{c \in \mathcal{C}} \mathit{AnnualTechnologyEmission}_{e,r,c,y} = \mathit{AnnualEmissions}_{e,r,y} \qquad \forall\, e \in \mathcal{E},\ r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`E7_EmissionsAccounting2`**

```math
\sum_{y \in \mathcal{Y}} \mathit{AnnualEmissions}_{e,r,y} = \mathit{ModelPeriodEmissions}_{e,r} - \mathrm{ModelPeriodExogenousEmission}_{e,r} \qquad \forall\, e \in \mathcal{E},\ r \in \mathcal{R}
```

**`E8_AnnualEmissionsLimit`**

```math
\mathit{AnnualEmissions}_{e,r,y} + \mathrm{AnnualExogenousEmission}_{e,r,y} \le \mathrm{AnnualEmissionLimit}_{e,r,y} \qquad \forall\, e \in \mathcal{E},\ r \in \mathcal{R},\ y \in \mathcal{Y} \,:\, \mathrm{AnnualEmissionLimit}_{e,r,y} \neq -1
```

**`E9_ModelPeriodEmissionsLimit`**

```math
\mathit{ModelPeriodEmissions}_{e,r} \le \mathrm{ModelPeriodEmissionLimit}_{e,r} \qquad \forall\, e \in \mathcal{E},\ r \in \mathcal{R} \,:\, \mathrm{ModelPeriodEmissionLimit}_{e,r} \neq -1
```

**`EBa10_EnergyBalanceEachTS4`**

```math
\mathit{Trade}_{f,r,i,y,g} = -\mathit{Trade}_{f,\mathrm{TradeReverse.reverse\_region}(r,\ g),i,y,\mathrm{TradeReverse.reverse\_partner}(r,\ g)} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y},\ g \in \mathcal{G} \,:\, \mathrm{TradeRoute}_{f,r,y,g} \neq 0
```

**`EBa11_EnergyBalanceEachTS5`**

```math
\mathit{Production}_{f,r,i,y} \ge \mathit{OutflowEachTS}_{f,r,i,y} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`EBa1_RateOfFuelProduction1`**

```math
\mathit{RateOfActivity}_{m,r,c,i,y} \cdot \mathrm{OutputActivityRatio}_{f,m,r,c,y} = \mathit{RateOfProductionByTechnologyByMode}_{f,m,r,c,i,y} \qquad \forall\, f \in \mathcal{F},\ m \in \mathcal{M},\ r \in \mathcal{R},\ c \in \mathcal{C},\ i \in \mathcal{I},\ y \in \mathcal{Y} \,:\, \mathrm{OutputActivityRatio}_{f,m,r,c,y} \neq 0
```

**`EBa2_RateOfFuelProduction2`**

```math
\sum_{m \in \mathcal{M}} \mathit{RateOfProductionByTechnologyByMode}_{f,m,r,c,i,y} = \mathit{RateOfProductionByTechnology}_{f,r,c,i,y} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ c \in \mathcal{C},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`EBa3_RateOfFuelProduction3`**

```math
\sum_{c \in \mathcal{C}} \mathit{RateOfProductionByTechnology}_{f,r,c,i,y} = \mathit{RateOfProduction}_{f,r,i,y} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y} \,:\, \sum_{m \in \mathcal{M}} \sum_{c \in \mathcal{C}} \mathrm{OutputActivityRatio}_{f,m,r,c,y} \neq 0
```

**`EBa4_RateOfFuelUse1`**

```math
\mathit{RateOfActivity}_{m,r,c,i,y} \cdot \mathrm{InputActivityRatio}_{f,m,r,c,y} = \mathit{RateOfUseByTechnologyByMode}_{f,m,r,c,i,y} \qquad \forall\, f \in \mathcal{F},\ m \in \mathcal{M},\ r \in \mathcal{R},\ c \in \mathcal{C},\ i \in \mathcal{I},\ y \in \mathcal{Y} \,:\, \mathrm{InputActivityRatio}_{f,m,r,c,y} \neq 0
```

**`EBa5_RateOfFuelUse2`**

```math
\sum_{m \in \mathcal{M}} \mathit{RateOfUseByTechnologyByMode}_{f,m,r,c,i,y} = \mathit{RateOfUseByTechnology}_{f,r,c,i,y} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ c \in \mathcal{C},\ i \in \mathcal{I},\ y \in \mathcal{Y} \,:\, \sum_{m \in \mathcal{M}} \mathrm{InputActivityRatio}_{f,m,r,c,y} \neq 0
```

**`EBa6_RateOfFuelUse3`**

```math
\sum_{c \in \mathcal{C}} \mathit{RateOfUseByTechnology}_{f,r,c,i,y} = \mathit{RateOfUse}_{f,r,i,y} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y} \,:\, \sum_{m \in \mathcal{M}} \sum_{c \in \mathcal{C}} \mathrm{InputActivityRatio}_{f,m,r,c,y} \neq 0
```

**`EBa7_EnergyBalanceEachTS1`**

```math
\mathit{RateOfProduction}_{f,r,i,y} \cdot \mathrm{YearSplit}_{i,y} = \mathit{Production}_{f,r,i,y} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y} \,:\, \sum_{m \in \mathcal{M}} \sum_{c \in \mathcal{C}} \mathrm{OutputActivityRatio}_{f,m,r,c,y} \neq 0
```

**`EBa8_EnergyBalanceEachTS2`**

```math
\mathit{RateOfUse}_{f,r,i,y} \cdot \mathrm{YearSplit}_{i,y} = \mathit{Use}_{f,r,i,y} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y} \,:\, \sum_{m \in \mathcal{M}} \sum_{c \in \mathcal{C}} \mathrm{InputActivityRatio}_{f,m,r,c,y} \neq 0
```

**`EBa9_EnergyBalanceEachTS3`**

```math
\mathit{RateOfDemand}_{f,r,i,y} \cdot \mathrm{YearSplit}_{i,y} = \mathit{Demand}_{f,r,i,y} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y} \,:\, \mathrm{SpecifiedAnnualDemand}_{f,r,y} \neq 0
```

**`EBb1_EnergyBalanceEachYear1`**

```math
\sum_{i \in \mathcal{I}} \mathit{Production}_{f,r,i,y} = \mathit{ProductionAnnual}_{f,r,y} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`EBb2_EnergyBalanceEachYear2`**

```math
\sum_{i \in \mathcal{I}} \mathit{Use}_{f,r,i,y} = \mathit{UseAnnual}_{f,r,y} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`EBb3_EnergyBalanceEachYear3`**

```math
\sum_{i \in \mathcal{I}} \mathit{Trade}_{f,r,i,y,g} = \mathit{TradeAnnual}_{f,r,y,g} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ y \in \mathcal{Y},\ g \in \mathcal{G}
```

**`EBb4_EnergyBalanceEachYear4`**

```math
\mathit{ProductionAnnual}_{f,r,y} \ge \mathit{OutflowAnnual}_{f,r,y} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`EQ_SpecifiedDemand`**

```math
\frac{\mathrm{SpecifiedAnnualDemand}_{f,r,y} \cdot \mathrm{SpecifiedDemandProfile}_{f,r,i,y}}{\mathrm{YearSplit}_{i,y}} = \mathit{RateOfDemand}_{f,r,i,y} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y} \,:\, \mathrm{SpecifiedAnnualDemand}_{f,r,y} \neq 0
```

**`NCC1_TotalAnnualMaxNewCapacityConstraint`**

```math
\mathit{NewCapacity}_{r,c,y} \le \mathrm{TotalAnnualMaxCapacityInvestment}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y} \,:\, \mathrm{TotalAnnualMaxCapacityInvestment}_{r,c,y} \neq -1
```

**`NCC2_TotalAnnualMinNewCapacityConstraint`**

```math
\mathit{NewCapacity}_{r,c,y} \ge \mathrm{TotalAnnualMinCapacityInvestment}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y} \,:\, \mathrm{TotalAnnualMinCapacityInvestment}_{r,c,y} > 0
```

**`OC1_OperatingCostsVariable`**

```math
\sum_{m \in \mathcal{M}} \mathit{TotalAnnualTechnologyActivityByMode}_{m,r,c,y} \cdot \mathrm{VariableCost}_{m,r,c,y} = \mathit{AnnualVariableOperatingCost}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y} \,:\, \sum_{m \in \mathcal{M}} \mathrm{VariableCost}_{m,r,c,y} \neq 0
```

**`OC2_OperatingCostsFixedAnnual`**

```math
\mathit{TotalCapacityAnnual}_{r,c,y} \cdot \mathrm{FixedCost}_{r,c,y} = \mathit{AnnualFixedOperatingCost}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`OC3_OperatingCostsTotalAnnual`**

```math
\mathit{AnnualFixedOperatingCost}_{r,c,y} + \mathit{AnnualVariableOperatingCost}_{r,c,y} = \mathit{OperatingCost}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`OC4_DiscountedOperatingCostsTotalAnnual`**

```math
\frac{\mathit{OperatingCost}_{r,c,y}}{\mathrm{DiscountFactorMid}_{r,y}} = \mathit{DiscountedOperatingCost}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`RE1_FuelProductionByTechnologyAnnual`**

```math
\sum_{i \in \mathcal{I}} \mathit{ProductionByTechnology}_{f,r,c,i,y} = \mathit{ProductionByTechnologyAnnual}_{f,r,c,y} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`RE2_TechIncluded`**

```math
\sum_{f \in \mathcal{F}} \sum_{c \in \mathcal{C}} \mathit{ProductionByTechnologyAnnual}_{f,r,c,y} \cdot \mathrm{RETagTechnology}_{r,c,y} = \mathit{TotalREProductionAnnual}_{r,y} \qquad \forall\, r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`RE3_FuelIncluded`**

```math
\sum_{f \in \mathcal{F}} \sum_{i \in \mathcal{I}} \mathit{RateOfProduction}_{f,r,i,y} \cdot \mathrm{YearSplit}_{i,y} \cdot \mathrm{RETagFuel}_{f,r,y} = \mathit{RETotalProductionOfTargetFuelAnnual}_{r,y} \qquad \forall\, r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`RE4_EnergyConstraint`**

```math
\mathrm{REMinProductionTarget}_{r,y} \cdot \mathit{RETotalProductionOfTargetFuelAnnual}_{r,y} \le \mathit{TotalREProductionAnnual}_{r,y} \qquad \forall\, r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`RE5_FuelUseByTechnologyAnnual`**

```math
\sum_{i \in \mathcal{I}} \mathit{RateOfUseByTechnology}_{f,r,c,i,y} \cdot \mathrm{YearSplit}_{i,y} = \mathit{UseByTechnologyAnnual}_{f,r,c,y} \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`RM1_ReserveMargin_TechnologiesIncluded_In_Activity_Units`**

```math
\sum_{c \in \mathcal{C}} \mathit{TotalCapacityAnnual}_{r,c,y} \cdot \mathrm{ReserveMarginTagTechnology}_{r,c,y} \cdot \mathrm{CapacityToActivityUnit}_{r,c} = \mathit{TotalCapacityInReserveMargin}_{r,y} \qquad \forall\, r \in \mathcal{R},\ y \in \mathcal{Y} \,:\, \mathrm{ReserveMargin}_{r,y} > 0
```

**`RM2_ReserveMargin_FuelsIncluded`**

```math
\sum_{f \in \mathcal{F}} \mathit{RateOfProduction}_{f,r,i,y} \cdot \mathrm{ReserveMarginTagFuel}_{f,r,y} = \mathit{DemandNeedingReserveMargin}_{r,i,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y} \,:\, \mathrm{ReserveMargin}_{r,y} > 0
```

**`RM3_ReserveMargin_Constraint`**

```math
\mathit{DemandNeedingReserveMargin}_{r,i,y} \cdot \mathrm{ReserveMargin}_{r,y} \le \mathit{TotalCapacityInReserveMargin}_{r,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y} \,:\, \mathrm{ReserveMargin}_{r,y} > 0
```

**`S11_and_S12_StorageLevelDayTypeStart`**

```math
\mathit{StorageLevelDayTypeStartCarried}_{a,r,s,t,y} = \mathit{StorageLevelDayTypeStart}_{a,r,s,t,y} \qquad \forall\, a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`S13_and_S14_and_S15_StorageLevelDayTypeFinish`**

```math
\mathit{StorageLevelDayTypeFinishCarried}_{a,r,s,t,y} = \mathit{StorageLevelDayTypeFinish}_{a,r,s,t,y} \qquad \forall\, a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`S1_RateOfStorageCharge`**

```math
\sum_{i \in \mathcal{I}} \sum_{m \in \mathcal{M}} \sum_{c \in \mathcal{C}} \mathit{RateOfActivity}_{m,r,c,i,y} \cdot \mathrm{TechnologyToStorage}_{m,r,t,c} \cdot \mathrm{Conversionls}_{s,i} \cdot \mathrm{Conversionld}_{a,i} \cdot \mathrm{Conversionlh}_{d,i} = \mathit{RateOfStorageCharge}_{d,a,r,s,t,y} \qquad \forall\, d \in \mathcal{D},\ a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`S2_RateOfStorageDischarge`**

```math
\sum_{i \in \mathcal{I}} \sum_{m \in \mathcal{M}} \sum_{c \in \mathcal{C}} \mathit{RateOfActivity}_{m,r,c,i,y} \cdot \mathrm{TechnologyFromStorage}_{m,r,t,c} \cdot \mathrm{Conversionls}_{s,i} \cdot \mathrm{Conversionld}_{a,i} \cdot \mathrm{Conversionlh}_{d,i} = \mathit{RateOfStorageDischarge}_{d,a,r,s,t,y} \qquad \forall\, d \in \mathcal{D},\ a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`S3_NetChargeWithinYear`**

```math
\sum_{i \in \mathcal{I}} \left( \mathit{RateOfStorageCharge}_{d,a,r,s,t,y} - \mathit{RateOfStorageDischarge}_{d,a,r,s,t,y} \right) \cdot \mathrm{YearSplit}_{i,y} \cdot \mathrm{Conversionls}_{s,i} \cdot \mathrm{Conversionld}_{a,i} \cdot \mathrm{Conversionlh}_{d,i} = \mathit{NetChargeWithinYear}_{d,a,r,s,t,y} \qquad \forall\, d \in \mathcal{D},\ a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`S4_NetChargeWithinDay`**

```math
\left( \mathit{RateOfStorageCharge}_{d,a,r,s,t,y} - \mathit{RateOfStorageDischarge}_{d,a,r,s,t,y} \right) \cdot \mathrm{DaySplit}_{d,y} = \mathit{NetChargeWithinDay}_{d,a,r,s,t,y} \qquad \forall\, d \in \mathcal{D},\ a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`S5_and_S6_StorageLevelYearStart`**

```math
\mathit{StorageLevelYearStartCarried}_{r,t,y} = \mathit{StorageLevelYearStart}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`S7_and_S8_StorageLevelYearFinish`**

```math
\mathit{StorageLevelYearFinishCarried}_{r,t,y} = \mathit{StorageLevelYearFinish}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`S9_and_S10_StorageLevelSeasonStart`**

```math
\mathit{StorageLevelSeasonStartCarried}_{r,s,t,y} = \mathit{StorageLevelSeasonStart}_{r,s,t,y} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`SC1_LowerLimit_BeginningOfDailyTimeBracketOfFirstInstanceOfDayTypeInFirstWeekConstraint`**

```math
0 \le \mathit{StorageLevelDayTypeStart}_{a,r,s,t,y} + \sum_{d' \in \mathcal{D} \,:\, 0 \le d - d' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{d',a,r,s,t,y} - \mathit{NetChargeWithinDay}_{d,a,r,s,t,y} - \mathit{StorageLowerLimit}_{r,t,y} \qquad \forall\, d \in \mathcal{D},\ a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`SC1_UpperLimit_BeginningOfDailyTimeBracketOfFirstInstanceOfDayTypeInFirstWeekConstraint`**

```math
\mathit{StorageLevelDayTypeStart}_{a,r,s,t,y} + \sum_{d' \in \mathcal{D} \,:\, 0 \le d - d' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{d',a,r,s,t,y} - \mathit{NetChargeWithinDay}_{d,a,r,s,t,y} - \mathit{StorageUpperLimit}_{r,t,y} \le 0 \qquad \forall\, d \in \mathcal{D},\ a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`SC2_LowerLimit_EndOfDailyTimeBracketOfLastInstanceOfDayTypeInFirstWeekConstraint`**

```math
0 \le \mathit{StorageLevelDayTypeStart}_{a,r,s,t,y} - \left( \sum_{d' \in \mathcal{D}} \mathit{NetChargeWithinDay}_{d',a - 1,r,s,t,y} - \left( \sum_{d' \in \mathcal{D} \,:\, 0 \le d - d' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{d',a - 1,r,s,t,y} \right) \right) - \mathit{StorageLowerLimit}_{r,t,y} \qquad \forall\, d \in \mathcal{D},\ a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{pos}(a) > 0
```

**`SC2_UpperLimit_EndOfDailyTimeBracketOfLastInstanceOfDayTypeInFirstWeekConstraint`**

```math
\mathit{StorageLevelDayTypeStart}_{a,r,s,t,y} - \left( \sum_{d' \in \mathcal{D}} \mathit{NetChargeWithinDay}_{d',a - 1,r,s,t,y} - \left( \sum_{d' \in \mathcal{D} \,:\, 0 \le d - d' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{d',a - 1,r,s,t,y} \right) \right) - \mathit{StorageUpperLimit}_{r,t,y} \le 0 \qquad \forall\, d \in \mathcal{D},\ a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{pos}(a) > 0
```

**`SC3_LowerLimit_EndOfDailyTimeBracketOfLastInstanceOfDayTypeInLastWeekConstraint`**

```math
0 \le \mathit{StorageLevelDayTypeFinish}_{a,r,s,t,y} - \left( \sum_{d' \in \mathcal{D}} \mathit{NetChargeWithinDay}_{d',a,r,s,t,y} - \left( \sum_{d' \in \mathcal{D} \,:\, 0 \le d - d' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{d',a,r,s,t,y} \right) \right) - \mathit{StorageLowerLimit}_{r,t,y} \qquad \forall\, d \in \mathcal{D},\ a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`SC3_UpperLimit_EndOfDailyTimeBracketOfLastInstanceOfDayTypeInLastWeekConstraint`**

```math
\mathit{StorageLevelDayTypeFinish}_{a,r,s,t,y} - \left( \sum_{d' \in \mathcal{D}} \mathit{NetChargeWithinDay}_{d',a,r,s,t,y} - \left( \sum_{d' \in \mathcal{D} \,:\, 0 \le d - d' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{d',a,r,s,t,y} \right) \right) - \mathit{StorageUpperLimit}_{r,t,y} \le 0 \qquad \forall\, d \in \mathcal{D},\ a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`SC4_LowerLimit_BeginningOfDailyTimeBracketOfFirstInstanceOfDayTypeInLastWeekConstraint`**

```math
0 \le \mathit{StorageLevelDayTypeFinish}_{a - 1,r,s,t,y} + \sum_{d' \in \mathcal{D} \,:\, 0 \le d - d' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{d',a,r,s,t,y} - \mathit{NetChargeWithinDay}_{d,a,r,s,t,y} - \mathit{StorageLowerLimit}_{r,t,y} \qquad \forall\, d \in \mathcal{D},\ a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{pos}(a) > 0
```

**`SC4_UpperLimit_BeginningOfDailyTimeBracketOfFirstInstanceOfDayTypeInLastWeekConstraint`**

```math
\mathit{StorageLevelDayTypeFinish}_{a - 1,r,s,t,y} + \sum_{d' \in \mathcal{D} \,:\, 0 \le d - d' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{d',a,r,s,t,y} - \mathit{NetChargeWithinDay}_{d,a,r,s,t,y} - \mathit{StorageUpperLimit}_{r,t,y} \le 0 \qquad \forall\, d \in \mathcal{D},\ a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{pos}(a) > 0
```

**`SC5_MaxChargeConstraint`**

```math
\mathit{RateOfStorageCharge}_{d,a,r,s,t,y} \le \mathrm{StorageMaxChargeRate}_{r,t} \qquad \forall\, d \in \mathcal{D},\ a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`SC6_MaxDischargeConstraint`**

```math
\mathit{RateOfStorageDischarge}_{d,a,r,s,t,y} \le \mathrm{StorageMaxDischargeRate}_{r,t} \qquad \forall\, d \in \mathcal{D},\ a \in \mathcal{A},\ r \in \mathcal{R},\ s \in \mathcal{S},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`SI10_TotalDiscountedCostByStorage`**

```math
\mathit{DiscountedCapitalInvestmentStorage}_{r,t,y} - \mathit{DiscountedSalvageValueStorage}_{r,t,y} = \mathit{TotalDiscountedStorageCost}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`SI1_StorageUpperLimit`**

```math
\mathit{AccumulatedNewStorageCapacity}_{r,t,y} + \mathrm{ResidualStorageCapacity}_{r,t,y} = \mathit{StorageUpperLimit}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`SI2_StorageLowerLimit`**

```math
\mathrm{MinStorageCharge}_{r,t,y} \cdot \mathit{StorageUpperLimit}_{r,t,y} = \mathit{StorageLowerLimit}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`SI3_TotalNewStorage`**

```math
\sum_{y' \in \mathcal{Y} \,:\, 0 \le y - y' < \mathrm{OperationalLifeStorage}} \mathit{NewStorageCapacity}_{r,t,y'} = \mathit{AccumulatedNewStorageCapacity}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`SI4_UndiscountedCapitalInvestmentStorage`**

```math
\mathrm{CapitalCostStorage}_{r,t,y} \cdot \mathit{NewStorageCapacity}_{r,t,y} = \mathit{CapitalInvestmentStorage}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`SI5_DiscountingCapitalInvestmentStorage`**

```math
\frac{\mathit{CapitalInvestmentStorage}_{r,t,y}}{\mathrm{DiscountFactorStorage}_{r,t,y}} = \mathit{DiscountedCapitalInvestmentStorage}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`SI6_SalvageValueStorageAtEndOfPeriod1`**

```math
0 = \mathit{SalvageValueStorage}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{OperationalLifeStorage}_{r,t} \le \mathrm{YearsUntilEnd}_{y}
```

**`SI7_SalvageValueStorageAtEndOfPeriod2`**

```math
\mathit{CapitalInvestmentStorage}_{r,t,y} \cdot \left( 1 - \frac{\mathrm{YearsUntilEnd}_{y}}{\mathrm{OperationalLifeStorage}_{r,t}} \right) = \mathit{SalvageValueStorage}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{DepreciationMethod}_{r} = 1 \wedge \mathrm{OperationalLifeStorage}_{r,t} > \mathrm{YearsUntilEnd}_{y} \wedge \mathrm{DiscountRateStorage}_{r,t} = 0 \vee \mathrm{DepreciationMethod}_{r} = 2 \wedge \mathrm{OperationalLifeStorage}_{r,t} > \mathrm{YearsUntilEnd}_{y}
```

**`SI8_SalvageValueStorageAtEndOfPeriod3`**

```math
\mathit{CapitalInvestmentStorage}_{r,t,y} \cdot \left( 1 - \frac{\left( 1 + \mathrm{DiscountRateStorage}_{r,t} \right)^{\mathrm{YearsUntilEnd}_{y}} - 1}{\left( 1 + \mathrm{DiscountRateStorage}_{r,t} \right)^{\mathrm{OperationalLifeStorage}_{r,t}} - 1} \right) = \mathit{SalvageValueStorage}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{DepreciationMethod}_{r} = 1 \wedge \mathrm{OperationalLifeStorage}_{r,t} > \mathrm{YearsUntilEnd}_{y} \wedge \mathrm{DiscountRateStorage}_{r,t} > 0
```

**`SI9_SalvageValueStorageDiscountedToStartYear`**

```math
\frac{\mathit{SalvageValueStorage}_{r,t,y}}{\left( 1 + \mathrm{DiscountRateStorage}_{r,t} \right)^{\mathrm{YearsSinceStart}_{y} + \mathrm{YearsUntilEnd}_{y}}} = \mathit{DiscountedSalvageValueStorage}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`SV1_SalvageValueAtEndOfPeriod1`**

```math
\mathit{SalvageValue}_{r,c,y} = \mathrm{CapitalCost}_{r,c,y} \cdot \mathit{NewCapacity}_{r,c,y} \cdot \mathrm{CapitalRecoveryFactor}_{r,c} \cdot \mathrm{PvAnnuity}_{r,c} \cdot \left( 1 - \frac{\left( 1 + \mathrm{DiscountRate}_{r} \right)^{\mathrm{YearsUntilEnd}_{y}} - 1}{\left( 1 + \mathrm{DiscountRate}_{r} \right)^{\mathrm{OperationalLife}_{r,c}} - 1} \right) \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y} \,:\, \mathrm{DepreciationMethod}_{r} = 1 \wedge \mathrm{OperationalLife}_{r,c} > \mathrm{YearsUntilEnd}_{y} \wedge \mathrm{DiscountRate}_{r} > 0
```

**`SV2_SalvageValueAtEndOfPeriod2`**

```math
\mathit{SalvageValue}_{r,c,y} = \mathrm{CapitalCost}_{r,c,y} \cdot \mathit{NewCapacity}_{r,c,y} \cdot \mathrm{CapitalRecoveryFactor}_{r,c} \cdot \mathrm{PvAnnuity}_{r,c} \cdot \left( 1 - \frac{\mathrm{YearsUntilEnd}_{y}}{\mathrm{OperationalLife}_{r,c}} \right) \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y} \,:\, \mathrm{DepreciationMethod}_{r} = 1 \wedge \mathrm{OperationalLife}_{r,c} > \mathrm{YearsUntilEnd}_{y} \wedge \mathrm{DiscountRate}_{r} = 0 \vee \mathrm{DepreciationMethod}_{r} = 2 \wedge \mathrm{OperationalLife}_{r,c} > \mathrm{YearsUntilEnd}_{y}
```

**`SV3_SalvageValueAtEndOfPeriod3`**

```math
\mathit{SalvageValue}_{r,c,y} = 0 \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y} \,:\, \mathrm{OperationalLife}_{r,c} \le \mathrm{YearsUntilEnd}_{y}
```

**`SV4_SalvageValueDiscountedToStartYear`**

```math
\mathit{DiscountedSalvageValue}_{r,c,y} = \frac{\mathit{SalvageValue}_{r,c,y}}{\left( 1 + \mathrm{DiscountRate}_{r} \right)^{\mathrm{YearsSinceStart}_{y} + \mathrm{YearsUntilEnd}_{y}}} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`TAC1_TotalModelHorizonTechnologyActivity`**

```math
\sum_{y \in \mathcal{Y}} \mathit{TotalTechnologyAnnualActivity}_{r,c,y} = \mathit{TotalTechnologyModelPeriodActivity}_{r,c} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C}
```

**`TAC2_TotalModelHorizonTechnologyActivityUpperLimit`**

```math
\mathit{TotalTechnologyModelPeriodActivity}_{r,c} \le \mathrm{TotalTechnologyModelPeriodActivityUpperLimit}_{r,c} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C} \,:\, \mathrm{TotalTechnologyModelPeriodActivityUpperLimit}_{r,c} \neq -1
```

**`TAC3_TotalModelHorizenTechnologyActivityLowerLimit`**

```math
\mathit{TotalTechnologyModelPeriodActivity}_{r,c} \ge \mathrm{TotalTechnologyModelPeriodActivityLowerLimit}_{r,c} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C} \,:\, \mathrm{TotalTechnologyModelPeriodActivityLowerLimit}_{r,c} > 0
```

**`TCC1_TotalAnnualMaxCapacityConstraint`**

```math
\mathit{TotalCapacityAnnual}_{r,c,y} \le \mathrm{TotalAnnualMaxCapacity}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y} \,:\, \mathrm{TotalAnnualMaxCapacity}_{r,c,y} \neq -1
```

**`TCC2_TotalAnnualMinCapacityConstraint`**

```math
\mathit{TotalCapacityAnnual}_{r,c,y} \ge \mathrm{TotalAnnualMinCapacity}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y} \,:\, \mathrm{TotalAnnualMinCapacity}_{r,c,y} > 0
```

**`TDC1_TotalDiscountedCostByTechnology`**

```math
\mathit{DiscountedCostByTechnology}_{r,c,y} = \mathit{TotalDiscountedCostByTechnology}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`TDC2_TotalDiscountedCost`**

```math
\mathit{DiscountedCostByRegion}_{r,y} = \mathit{TotalDiscountedCost}_{r,y} \qquad \forall\, r \in \mathcal{R},\ y \in \mathcal{Y}
```

#### Assumptions

**`annual_activity_limits_do_not_cross`**

```math
\mathrm{TotalTechnologyAnnualActivityUpperLimit}_{r,c,y} \ge \mathrm{TotalTechnologyAnnualActivityLowerLimit}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y} \,:\, \mathrm{TotalTechnologyAnnualActivityUpperLimit}_{r,c,y} \neq -1 \wedge \mathrm{TotalTechnologyAnnualActivityUpperLimit}_{r,c,y} \neq 0 \wedge \mathrm{TotalTechnologyAnnualActivityLowerLimit}_{r,c,y} \neq 0
```

**`capacity_investment_bounds_do_not_cross`**

```math
\mathrm{TotalAnnualMaxCapacityInvestment}_{r,c,y} \ge \mathrm{TotalAnnualMinCapacityInvestment}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y} \,:\, \mathrm{TotalAnnualMaxCapacityInvestment}_{r,c,y} \neq -1 \wedge \mathrm{TotalAnnualMinCapacityInvestment}_{r,c,y} \neq 0
```

**`conversion_ld_is_binary`**

```math
\mathrm{Conversionld}_{a,i} = 0 \vee \mathrm{Conversionld}_{a,i} = 1 \qquad \forall\, a \in \mathcal{A},\ i \in \mathcal{I}
```

**`conversion_lh_is_binary`**

```math
\mathrm{Conversionlh}_{d,i} = 0 \vee \mathrm{Conversionlh}_{d,i} = 1 \qquad \forall\, d \in \mathcal{D},\ i \in \mathcal{I}
```

**`conversion_ls_is_binary`**

```math
\mathrm{Conversionls}_{s,i} = 0 \vee \mathrm{Conversionls}_{s,i} = 1 \qquad \forall\, s \in \mathcal{S},\ i \in \mathcal{I}
```

**`max_capacity_can_meet_min_activity`**

```math
\left( \sum_{i \in \mathcal{I}} \mathrm{CapacityFactor}_{r,c,i,y} \cdot \mathrm{YearSplit}_{i,y} \right) \cdot \mathrm{TotalAnnualMaxCapacity}_{r,c,y} \cdot \mathrm{AvailabilityFactor}_{r,c,y} \cdot \mathrm{CapacityToActivityUnit}_{r,c} \ge \mathrm{TotalTechnologyAnnualActivityLowerLimit}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y} \,:\, \mathrm{TotalAnnualMaxCapacity}_{r,c,y} \neq 0 \wedge \mathrm{TotalAnnualMaxCapacity}_{r,c,y} \neq -1 \wedge \mathrm{TotalTechnologyAnnualActivityLowerLimit}_{r,c,y} \neq 0 \wedge \mathrm{AvailabilityFactor}_{r,c,y} \neq 0 \wedge \mathrm{CapacityToActivityUnit}_{r,c} \neq 0
```

**`model_period_activity_limit_covers_annual_limits`**

```math
\mathrm{TotalTechnologyModelPeriodActivityLowerLimit}_{r,c} \ge \sum_{y \in \mathcal{Y}} \mathrm{TotalTechnologyAnnualActivityLowerLimit}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C} \,:\, \mathrm{TotalTechnologyModelPeriodActivityLowerLimit}_{r,c} \neq 0
```

**`operational_life_is_not_negative`**

```math
\mathrm{OperationalLife}_{r,c} \ge 0 \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C}
```

**`operational_life_storage_is_not_negative`**

```math
\mathrm{OperationalLifeStorage}_{r,t} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T}
```

**`re_tag_fuel_is_binary`**

```math
\mathrm{RETagFuel}_{f,r,y} = 0 \vee \mathrm{RETagFuel}_{f,r,y} = 1 \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`re_tag_technology_is_binary`**

```math
\mathrm{RETagTechnology}_{r,c,y} = 0 \vee \mathrm{RETagTechnology}_{r,c,y} = 1 \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`reserve_margin_tag_fuel_is_binary`**

```math
\mathrm{ReserveMarginTagFuel}_{f,r,y} = 0 \vee \mathrm{ReserveMarginTagFuel}_{f,r,y} = 1 \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`reserve_margin_tag_technology_is_a_share`**

```math
\mathrm{ReserveMarginTagTechnology}_{r,c,y} \ge 0 \wedge \mathrm{ReserveMarginTagTechnology}_{r,c,y} \le 1 \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y}
```

**`residual_and_min_investment_within_max_capacity`**

```math
\mathrm{TotalAnnualMaxCapacity}_{r,c,y} \ge \mathrm{ResidualCapacity}_{r,c,y} + \mathrm{TotalAnnualMinCapacityInvestment}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y} \,:\, \mathrm{TotalAnnualMaxCapacity}_{r,c,y} \neq -1 \wedge \mathrm{ResidualCapacity}_{r,c,y} \neq 0
```

**`residual_capacity_within_max_capacity`**

```math
\mathrm{TotalAnnualMaxCapacity}_{r,c,y} \ge \mathrm{ResidualCapacity}_{r,c,y} \qquad \forall\, r \in \mathcal{R},\ c \in \mathcal{C},\ y \in \mathcal{Y} \,:\, \mathrm{TotalAnnualMaxCapacity}_{r,c,y} \neq -1 \wedge \mathrm{ResidualCapacity}_{r,c,y} \neq 0
```

**`storage_shares_are_non_negative`**

```math
\mathrm{TechnologyToStorage}_{m,r,t,c} \ge 0 \wedge \mathrm{TechnologyFromStorage}_{m,r,t,c} \ge 0 \qquad \forall\, m \in \mathcal{M},\ r \in \mathcal{R},\ t \in \mathcal{T},\ c \in \mathcal{C}
```

**`trade_route_is_binary`**

```math
\mathrm{TradeRoute}_{f,r,y,g} = 0 \vee \mathrm{TradeRoute}_{f,r,y,g} = 1 \qquad \forall\, f \in \mathcal{F},\ r \in \mathcal{R},\ y \in \mathcal{Y},\ g \in \mathcal{G}
```

**`year_split_sums_to_one`**

```math
\sum_{i \in \mathcal{I}} \mathrm{YearSplit}_{i,y} \ge 0.9999 \wedge \sum_{i \in \mathcal{I}} \mathrm{YearSplit}_{i,y} \le 1.0001 \qquad \forall\, y \in \mathcal{Y}
```

**`years_since_start_counts_from_the_first_year`**

```math
\mathrm{YearsSinceStart}_{y} = 0 \qquad \forall\, y \in \mathcal{Y} \,:\, \mathrm{pos}(y) = 0
```

**`years_until_end_counts_to_the_last_year`**

```math
\mathrm{YearsUntilEnd}_{y} = 1 \qquad \forall\, y \in \mathcal{Y} \,:\, \mathrm{pos}(y) = \lvert \mathcal{Y} \rvert - 1
```

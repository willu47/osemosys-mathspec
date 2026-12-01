OSeMOSYS fast, the Open Source energy MOdelling SYStem, translated faithfully from the GNU MathProg file osemosys\_fast.txt, its bugs included. It finds the least discounted cost of meeting demand for fuels in every region, over the whole model period, by choosing new capacity, activity, storage and trade. Fast declares 18 variables and substitutes every other quantity of the long formulation into the constraints that read it; each such quantity is an expression here, with the name and dimensions of the long formulation's variable, so it adds no column and no bound. Fast's sparsity sets (MODEperTECHNOLOGY, MODExTECHNOLOGYperFUELout and its kin, TIMESLICEofSDB) are `where:` masks and zero coefficients. Each variable and constraint keeps its MathProg name, and a comment cites its line in osemosys\_fast.txt. Where the MathProg file computes a value from the coordinates of YEAR (`y - min(YEAR)`, `max(YEAR) - y`), the data supplies it as a parameter (YearsSinceStart, YearsUntilEnd), because an expression here cannot read a dimension's coordinates. A lag of one year, season or day type (`y-1`, `ls-1`, `ld-1`) is a shift of one position, so the file assumes, as OSeMOSYS does, that YEAR, SEASON and DAYTYPE are consecutive integers. The default values of OSeMOSYS parameters, such as -1 for "no limit", are data preparation: the data arrives with them filled in, as otoole writes it.

#### Sets

| Symbol | Meaning |
|---|---|
| $`\mathcal{R}`$ | index $`r`$ — `REGION` with $`\mathrm{TradeReverse}: \mathcal{R} \times \mathcal{G} \to \mathcal{R} \times \mathcal{G}`$ — regions, each balancing its own fuels |
| $`\mathcal{T}`$ | index $`t`$ — `TECHNOLOGY` — technologies, anything that converts, stores or delivers a fuel |
| $`\mathcal{I}`$ | index $`i`$ — `TIMESLICE` — the time slices a year is divided into |
| $`\mathcal{F}`$ | index $`f`$ — `FUEL` — fuels, energy carriers and energy services |
| $`\mathcal{Y}`$ | index $`y`$ — `YEAR` — years of the model period, consecutive integers |
| $`\mathcal{M}`$ | index $`m`$ — `MODE_OF_OPERATION` — the modes a technology runs in, each with its own input and output ratios |
| $`\mathcal{S}`$ | index $`s`$ — `STORAGE` — storage facilities |
| $`\mathcal{E}`$ | index $`e`$ — `EMISSION` — emissions, any output tracked and penalised or capped |
| $`\mathcal{G}`$ | index $`g`$ — `_REGION` with $`\mathrm{TradeReverse}: \mathcal{R} \times \mathcal{G} \to \mathcal{R} \times \mathcal{G}`$ — the same labels as REGION, standing for the other end of a trade route — OSeMOSYS's `rr` |
| $`\mathcal{A}`$ | index $`a`$ — `SEASON` — seasons, consecutive integers in their chronological order |
| $`\mathcal{D}`$ | index $`d`$ — `DAYTYPE` — day types, consecutive integers in their chronological order |
| $`\mathcal{L}`$ | index $`l`$ — `DAILYTIMEBRACKET` — the brackets a day is divided into, integers in their chronological order |

#### Parameters

| Symbol | Meaning |
|---|---|
| $`\mathrm{YearSplit}`$ | `YearSplit` over $`\mathcal{I} \times \mathcal{Y}`$ — the fraction of a year each time slice stands for |
| $`\mathrm{DiscountRate}`$ | `DiscountRate` over $`\mathcal{R}`$ — the region's discount rate |
| $`\mathrm{YearsSinceStart}`$ | `YearsSinceStart` over $`\mathcal{Y}`$ — years from the first year of the model period to this one, `y - min(YEAR)`, data prep |
| $`\mathrm{YearsUntilEnd}`$ | `YearsUntilEnd` over $`\mathcal{Y}`$ — years from this one to the end of the model period, this year included, `max(YEAR) - y + 1`, data prep. `YearsSinceStart + YearsUntilEnd` is the length of the model period in every year |
| $`\mathrm{OperationalLife}`$ | `OperationalLife` over $`\mathcal{R} \times \mathcal{T}`$ — the years a unit of new capacity stays in service |
| $`\mathrm{SpecifiedAnnualDemand}`$ | `SpecifiedAnnualDemand` over $`\mathcal{R} \times \mathcal{F} \times \mathcal{Y}`$ — the annual demand for a fuel that has to be met in every time slice |
| $`\mathrm{CapacityToActivityUnit}`$ | `CapacityToActivityUnit` over $`\mathcal{R} \times \mathcal{T}`$ — the activity one unit of capacity yields when run for a whole year |
| $`\mathrm{CapacityFactor}`$ | `CapacityFactor` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{I} \times \mathcal{Y}`$ — the most a unit of capacity can run in a time slice, per unit |
| $`\mathrm{AvailabilityFactor}`$ | `AvailabilityFactor` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the share of the year capacity is available, after planned maintenance |
| $`\mathrm{ResidualCapacity}`$ | `ResidualCapacity` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — capacity already installed before the model period, still in service |
| $`\mathrm{TechnologyToStorage}`$ | `TechnologyToStorage` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{S} \times \mathcal{M}`$ — the share of a technology's activity in a mode that charges the storage |
| $`\mathrm{TechnologyFromStorage}`$ | `TechnologyFromStorage` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{S} \times \mathcal{M}`$ — the share of a technology's activity in a mode that discharges the storage |
| $`\mathrm{EmissionActivityRatio}`$ | `EmissionActivityRatio` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{E} \times \mathcal{M} \times \mathcal{Y}`$ — emission released per unit of activity in a mode |
| $`\mathrm{SpecifiedDemandProfile}`$ | `SpecifiedDemandProfile` over $`\mathcal{R} \times \mathcal{F} \times \mathcal{I} \times \mathcal{Y}`$ — the share of the annual specified demand falling in each time slice |
| $`\mathrm{CapacityOfOneTechnologyUnit}`$ | `CapacityOfOneTechnologyUnit` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the size of one unit where capacity is built in whole units; zero where it is continuous |
| $`\mathrm{AccumulatedAnnualDemand}`$ | `AccumulatedAnnualDemand` over $`\mathcal{R} \times \mathcal{F} \times \mathcal{Y}`$ — an annual demand for a fuel that may be met at any time of the year |
| $`\mathrm{InputActivityRatio}`$ | `InputActivityRatio` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{F} \times \mathcal{M} \times \mathcal{Y}`$ — fuel used per unit of activity in a mode |
| $`\mathrm{OutputActivityRatio}`$ | `OutputActivityRatio` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{F} \times \mathcal{M} \times \mathcal{Y}`$ — fuel produced per unit of activity in a mode |
| $`\mathrm{TradeRoute}`$ | `TradeRoute` over $`\mathcal{R} \times \mathcal{G} \times \mathcal{F} \times \mathcal{Y}`$ — one where fuel may be traded from the region to the other, zero elsewhere |
| $`\mathrm{DiscountRateStorage}`$ | `DiscountRateStorage` over $`\mathcal{R} \times \mathcal{S}`$ — the discount rate of a storage facility |
| $`\mathrm{DaySplit}`$ | `DaySplit` over $`\mathcal{L} \times \mathcal{Y}`$ — the fraction of a year one daily time bracket stands for |
| $`\mathrm{Conversionls}`$ | `Conversionls` over $`\mathcal{I} \times \mathcal{A}`$ — one where the time slice falls in the season, zero elsewhere |
| $`\mathrm{Conversionld}`$ | `Conversionld` over $`\mathcal{I} \times \mathcal{D}`$ — one where the time slice falls on the day type, zero elsewhere |
| $`\mathrm{Conversionlh}`$ | `Conversionlh` over $`\mathcal{I} \times \mathcal{L}`$ — one where the time slice falls in the daily time bracket, zero elsewhere |
| $`\mathrm{DaysInDayType}`$ | `DaysInDayType` over $`\mathcal{A} \times \mathcal{D} \times \mathcal{Y}`$ — how many days of the day type one week of the season holds |
| $`\mathrm{DailyTimeBracketCount}`$ | `DailyTimeBracketCount` (scalar) — how many daily time brackets there are, data prep — the width of a window that reaches back to the first bracket of the day from any other |
| $`\mathrm{StorageLevelStart}`$ | `StorageLevelStart` over $`\mathcal{R} \times \mathcal{S}`$ — the storage level at the start of the first year |
| $`\mathrm{StorageMaxChargeRate}`$ | `StorageMaxChargeRate` over $`\mathcal{R} \times \mathcal{S}`$ — the highest rate the storage charges at |
| $`\mathrm{StorageMaxDischargeRate}`$ | `StorageMaxDischargeRate` over $`\mathcal{R} \times \mathcal{S}`$ — the highest rate the storage discharges at |
| $`\mathrm{MinStorageCharge}`$ | `MinStorageCharge` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{Y}`$ — the lowest storage level, as a share of the storage's capacity |
| $`\mathrm{OperationalLifeStorage}`$ | `OperationalLifeStorage` over $`\mathcal{R} \times \mathcal{S}`$ — the years new storage capacity stays in service |
| $`\mathrm{CapitalCostStorage}`$ | `CapitalCostStorage` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{Y}`$ — the cost of one unit of new storage capacity |
| $`\mathrm{ResidualStorageCapacity}`$ | `ResidualStorageCapacity` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{Y}`$ — storage capacity already installed before the model period |
| $`\mathrm{DiscountRateIdv}`$ | `DiscountRateIdv` over $`\mathcal{R} \times \mathcal{T}`$ — the technology's own discount rate, which only its capital recovery factor reads; DiscountRate where the data gives none |
| $`\mathrm{CapitalCost}`$ | `CapitalCost` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the cost of one unit of new capacity |
| $`\mathrm{VariableCost}`$ | `VariableCost` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{M} \times \mathcal{Y}`$ — the cost of one unit of activity in a mode |
| $`\mathrm{FixedCost}`$ | `FixedCost` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the annual cost of one unit of installed capacity |
| $`\mathrm{TotalAnnualMaxCapacity}`$ | `TotalAnnualMaxCapacity` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the most capacity a technology may have in a year; -1 for no limit |
| $`\mathrm{TotalAnnualMinCapacity}`$ | `TotalAnnualMinCapacity` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the least capacity a technology must have in a year |
| $`\mathrm{TotalAnnualMaxCapacityInvestment}`$ | `TotalAnnualMaxCapacityInvestment` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the most new capacity a technology may gain in a year; -1 for no limit |
| $`\mathrm{TotalAnnualMinCapacityInvestment}`$ | `TotalAnnualMinCapacityInvestment` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the least new capacity a technology must gain in a year |
| $`\mathrm{TotalTechnologyAnnualActivityUpperLimit}`$ | `TotalTechnologyAnnualActivityUpperLimit` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the most activity a technology may have in a year; -1 for no limit |
| $`\mathrm{TotalTechnologyAnnualActivityLowerLimit}`$ | `TotalTechnologyAnnualActivityLowerLimit` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the least activity a technology must have in a year |
| $`\mathrm{TotalTechnologyModelPeriodActivityUpperLimit}`$ | `TotalTechnologyModelPeriodActivityUpperLimit` over $`\mathcal{R} \times \mathcal{T}`$ — the most activity a technology may have over the model period; -1 for no limit |
| $`\mathrm{TotalTechnologyModelPeriodActivityLowerLimit}`$ | `TotalTechnologyModelPeriodActivityLowerLimit` over $`\mathcal{R} \times \mathcal{T}`$ — the least activity a technology must have over the model period |
| $`\mathrm{ReserveMarginTagTechnology}`$ | `ReserveMarginTagTechnology` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the share of a technology's capacity that counts towards the reserve margin |
| $`\mathrm{ReserveMarginTagFuel}`$ | `ReserveMarginTagFuel` over $`\mathcal{R} \times \mathcal{F} \times \mathcal{Y}`$ — one where production of the fuel needs a reserve margin, zero elsewhere |
| $`\mathrm{ReserveMargin}`$ | `ReserveMargin` over $`\mathcal{R} \times \mathcal{Y}`$ — the capacity that has to stand behind peak production, as a multiple of it |
| $`\mathrm{RETagTechnology}`$ | `RETagTechnology` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — one where the technology is renewable, zero elsewhere |
| $`\mathrm{RETagFuel}`$ | `RETagFuel` over $`\mathcal{R} \times \mathcal{F} \times \mathcal{Y}`$ — one where the fuel counts towards the renewable target, zero elsewhere |
| $`\mathrm{REMinProductionTarget}`$ | `REMinProductionTarget` over $`\mathcal{R} \times \mathcal{Y}`$ — the least share of target-fuel production that has to be renewable |
| $`\mathrm{EmissionsPenalty}`$ | `EmissionsPenalty` over $`\mathcal{R} \times \mathcal{E} \times \mathcal{Y}`$ — the cost of one unit of emission |
| $`\mathrm{AnnualExogenousEmission}`$ | `AnnualExogenousEmission` over $`\mathcal{R} \times \mathcal{E} \times \mathcal{Y}`$ — emission released in a year by anything outside the model |
| $`\mathrm{AnnualEmissionLimit}`$ | `AnnualEmissionLimit` over $`\mathcal{R} \times \mathcal{E} \times \mathcal{Y}`$ — the most emission a year may release; -1 for no limit |
| $`\mathrm{ModelPeriodExogenousEmission}`$ | `ModelPeriodExogenousEmission` over $`\mathcal{R} \times \mathcal{E}`$ — emission released over the model period by anything outside the model |
| $`\mathrm{ModelPeriodEmissionLimit}`$ | `ModelPeriodEmissionLimit` over $`\mathcal{R} \times \mathcal{E}`$ — the most emission the model period may release; -1 for no limit |

#### Variables

| Symbol | Meaning |
|---|---|
| $`\mathit{NumberOfNewTechnologyUnits}`$ | `NumberOfNewTechnologyUnits` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — how many whole units are built in the year; fast declares it everywhere, and it exists here only where capacity comes in units, since nothing reads it anywhere else |
| $`\mathit{NewCapacity}`$ | `NewCapacity` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — capacity built in the year |
| $`\mathit{RateOfActivity}`$ | `RateOfActivity` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{T} \times \mathcal{M} \times \mathcal{Y}`$ — the rate a technology runs at in a mode, in a time slice; only in the modes fast lets it run in |
| $`\mathit{UseAnnual}`$ | `UseAnnual` over $`\mathcal{R} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel used over the year; read by no constraint |
| $`\mathit{Trade}`$ | `Trade` over $`\mathcal{R} \times \mathcal{G} \times \mathcal{I} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel sent from the region to the other in a time slice; negative where it is received |
| $`\mathit{NewStorageCapacity}`$ | `NewStorageCapacity` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{Y}`$ — storage capacity built in the year |
| $`\mathit{SalvageValueStorage}`$ | `SalvageValueStorage` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{Y}`$ — what the storage capacity built in the year is still worth at the end of the model period; only SI6 defines it, since fast comments SI7 and SI8 out |
| $`\mathit{StorageLevelYearStart}`$ | `StorageLevelYearStart` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{Y}`$ — the storage level at the start of the year |
| $`\mathit{StorageLevelYearFinish}`$ | `StorageLevelYearFinish` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{Y}`$ — the storage level at the end of the year |
| $`\mathit{StorageLevelSeasonStart}`$ | `StorageLevelSeasonStart` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{A} \times \mathcal{Y}`$ — the storage level at the start of the season |
| $`\mathit{StorageLevelDayTypeStart}`$ | `StorageLevelDayTypeStart` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{A} \times \mathcal{D} \times \mathcal{Y}`$ — the storage level at the start of the first day of the day type |
| $`\mathit{StorageLevelDayTypeFinish}`$ | `StorageLevelDayTypeFinish` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{A} \times \mathcal{D} \times \mathcal{Y}`$ — the storage level at the end of the last day of the day type |
| $`\mathit{VariableOperatingCost}`$ | `VariableOperatingCost` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{I} \times \mathcal{Y}`$ — the variable operating cost in a time slice; read by no constraint |
| $`\mathit{SalvageValue}`$ | `SalvageValue` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — what the capacity built in the year is still worth at the end of the model period |
| $`\mathit{DiscountedSalvageValue}`$ | `DiscountedSalvageValue` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the salvage value, discounted to the first year |
| $`\mathit{OperatingCost}`$ | `OperatingCost` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the undiscounted fixed and variable operating cost of the year; read by no constraint |
| $`\mathit{DiscountedTechnologyEmissionsPenalty}`$ | `DiscountedTechnologyEmissionsPenalty` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the emissions penalty of the year, discounted to the first year from mid-year |
| $`\mathit{ModelPeriodEmissions}`$ | `ModelPeriodEmissions` over $`\mathcal{R} \times \mathcal{E}`$ — the emission the region releases over the model period; read by no constraint |

#### Definitions

| Symbol | Meaning |
|---|---|
| $`\mathrm{Demand}`$ | `Demand` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel demanded in a time slice |
| $`\mathrm{RateOfDemand}`$ | `RateOfDemand` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{F} \times \mathcal{Y}`$ — the rate a fuel is demanded at in a time slice, EQ\_SpecifiedDemand in osemosys.txt |
| $`\mathit{AccumulatedNewCapacity}`$ | `AccumulatedNewCapacity` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — new capacity built in the model period and still in service — MathProg's `sum{yy in YEAR: y-yy < OperationalLife && y-yy >= 0}` |
| $`\mathit{TotalCapacityAnnual}`$ | `TotalCapacityAnnual` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — all capacity in service in the year |
| $`\mathit{RateOfProductionByTechnologyByMode}`$ | `RateOfProductionByTechnologyByMode` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{T} \times \mathcal{M} \times \mathcal{F} \times \mathcal{Y}`$ — the rate a technology produces a fuel at in a mode |
| $`\mathit{RateOfProductionByTechnology}`$ | `RateOfProductionByTechnology` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{T} \times \mathcal{F} \times \mathcal{Y}`$ — the rate a technology produces a fuel at, over every mode |
| $`\mathit{RateOfUseByTechnologyByMode}`$ | `RateOfUseByTechnologyByMode` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{T} \times \mathcal{M} \times \mathcal{F} \times \mathcal{Y}`$ — the rate a technology uses a fuel at in a mode |
| $`\mathit{RateOfUseByTechnology}`$ | `RateOfUseByTechnology` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{T} \times \mathcal{F} \times \mathcal{Y}`$ — the rate a technology uses a fuel at, over every mode |
| $`\mathit{ProductionAnnual}`$ | `ProductionAnnual` over $`\mathcal{R} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel produced over the year, EBb1 in osemosys.txt |
| $`\mathit{OutflowEachTS}`$ | `OutflowEachTS` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel production has to cover in a time slice, demand and use, with every outflow another fragment adds to it |
| $`\mathit{OutflowAnnual}`$ | `OutflowAnnual` over $`\mathcal{R} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel production has to cover over the year, use and accumulated demand, with every outflow another fragment adds to it |
| $`\mathit{OutflowEachTSOfTrade}`$ | `OutflowEachTSOfTrade` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel the region sends to other regions in a time slice, less what it receives |
| $`\mathit{OutflowAnnualOfTrade}`$ | `OutflowAnnualOfTrade` over $`\mathcal{R} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel the region sends to other regions over the year, less what it receives |
| $`\mathit{TradeAnnual}`$ | `TradeAnnual` over $`\mathcal{R} \times \mathcal{G} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel sent from the region to the other over the year, EBb3 in osemosys.txt |
| $`\mathit{TotalAnnualTechnologyActivityByMode}`$ | `TotalAnnualTechnologyActivityByMode` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{M} \times \mathcal{Y}`$ — a technology's activity in a mode over the year |
| $`\mathit{ProductionByTechnology}`$ | `ProductionByTechnology` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{T} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel a technology produces in a time slice |
| $`\mathit{ProductionByTechnologyAnnual}`$ | `ProductionByTechnologyAnnual` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel a technology produces over the year |
| $`\mathit{UseByTechnology}`$ | `UseByTechnology` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{T} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel a technology uses in a time slice |
| $`\mathrm{DiscountFactorStorage}`$ | `DiscountFactorStorage` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{Y}`$ — what one unit of storage cost at the start of the year is worth in the first year |
| $`\mathit{DiscountedCapitalInvestmentStorage}`$ | `DiscountedCapitalInvestmentStorage` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{Y}`$ — the cost of the storage capacity built in the year, discounted to the first year, SI5 in osemosys.txt |
| $`\mathit{RateOfStorageCharge}`$ | `RateOfStorageCharge` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{A} \times \mathcal{D} \times \mathcal{L} \times \mathcal{Y}`$ — the rate the storage charges at in a daily time bracket |
| $`\mathit{RateOfStorageDischarge}`$ | `RateOfStorageDischarge` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{A} \times \mathcal{D} \times \mathcal{L} \times \mathcal{Y}`$ — the rate the storage discharges at in a daily time bracket |
| $`\mathit{NetChargeWithinYear}`$ | `NetChargeWithinYear` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{A} \times \mathcal{D} \times \mathcal{L} \times \mathcal{Y}`$ — the net charge into the storage in a daily time bracket, over the year |
| $`\mathit{NetChargeWithinDay}`$ | `NetChargeWithinDay` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{A} \times \mathcal{D} \times \mathcal{L} \times \mathcal{Y}`$ — the net charge into the storage in a daily time bracket, over one day |
| $`\mathit{StorageUpperLimit}`$ | `StorageUpperLimit` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{Y}`$ — the highest level the storage may hold, its capacity |
| $`\mathit{StorageLowerLimit}`$ | `StorageLowerLimit` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{Y}`$ — the lowest level the storage may hold |
| $`\mathit{DiscountedCostOfStorage}`$ | `DiscountedCostOfStorage` over $`\mathcal{R} \times \mathcal{Y}`$ — the discounted cost of every storage facility in the region in the year, plus, as fast writes it, its discounted salvage value |
| $`\mathit{StorageLevelYearStartCarried}`$ | `StorageLevelYearStartCarried` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{Y}`$ — the storage level a year starts with — the initial level, or where the previous year ended |
| $`\mathit{StorageLevelYearFinishCarried}`$ | `StorageLevelYearFinishCarried` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{Y}`$ — the storage level a year ends with — where the next year starts, or the last year's own balance |
| $`\mathit{StorageLevelSeasonStartCarried}`$ | `StorageLevelSeasonStartCarried` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{A} \times \mathcal{Y}`$ — the storage level a season starts with — where the year starts, or where the previous season ended |
| $`\mathit{StorageLevelDayTypeStartCarried}`$ | `StorageLevelDayTypeStartCarried` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{A} \times \mathcal{D} \times \mathcal{Y}`$ — the storage level a day type starts with — where the season starts, or where the previous day type ended |
| $`\mathit{StorageLevelDayTypeFinishCarried}`$ | `StorageLevelDayTypeFinishCarried` over $`\mathcal{R} \times \mathcal{S} \times \mathcal{A} \times \mathcal{D} \times \mathcal{Y}`$ — the storage level a day type ends with — where the year ends after the last day type of the last season, where the next season starts after the last day type of any other, and otherwise the next day type's finish less what that day type charges |
| $`\mathrm{DiscountFactor}`$ | `DiscountFactor` over $`\mathcal{R} \times \mathcal{Y}`$ — what one unit of cost at the start of the year is worth in the first year |
| $`\mathrm{DiscountFactorMid}`$ | `DiscountFactorMid` over $`\mathcal{R} \times \mathcal{Y}`$ — what one unit of cost in the middle of the year is worth in the first year |
| $`\mathrm{CapitalRecoveryFactor}`$ | `CapitalRecoveryFactor` over $`\mathcal{R} \times \mathcal{T}`$ — the share of a technology's capital cost paid each year over its operational life, at its own discount rate DiscountRateIdv |
| $`\mathrm{PvAnnuity}`$ | `PvAnnuity` over $`\mathcal{R} \times \mathcal{T}`$ — the present value of an annuity over a technology's operational life |
| $`\mathit{CapitalInvestment}`$ | `CapitalInvestment` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the undiscounted cost of the capacity built in the year |
| $`\mathit{DiscountedCapitalInvestment}`$ | `DiscountedCapitalInvestment` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the cost of the capacity built in the year, discounted to the first year, CC2 in osemosys.txt |
| $`\mathit{AnnualVariableOperatingCost}`$ | `AnnualVariableOperatingCost` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the undiscounted variable operating cost of the year |
| $`\mathit{AnnualFixedOperatingCost}`$ | `AnnualFixedOperatingCost` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the undiscounted fixed operating cost of the year |
| $`\mathit{DiscountedOperatingCost}`$ | `DiscountedOperatingCost` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the operating cost of the year, discounted to the first year from mid-year, OC4 in osemosys.txt |
| $`\mathit{DiscountedCostByTechnology}`$ | `DiscountedCostByTechnology` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the discounted cost of a technology in the year, less its discounted salvage value, with every cost another fragment adds to it |
| $`\mathit{TotalDiscountedCost}`$ | `TotalDiscountedCost` over $`\mathcal{R} \times \mathcal{Y}`$ — every discounted cost of the region in the year, with every cost another fragment adds to it |
| $`\mathit{TotalTechnologyAnnualActivity}`$ | `TotalTechnologyAnnualActivity` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — a technology's activity over the year |
| $`\mathit{TotalTechnologyModelPeriodActivity}`$ | `TotalTechnologyModelPeriodActivity` over $`\mathcal{R} \times \mathcal{T}`$ — a technology's activity over the model period |
| $`\mathit{AnnualTechnologyEmissionByMode}`$ | `AnnualTechnologyEmissionByMode` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{E} \times \mathcal{M} \times \mathcal{Y}`$ — the emission a technology releases in a mode over the year |
| $`\mathit{AnnualTechnologyEmission}`$ | `AnnualTechnologyEmission` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{E} \times \mathcal{Y}`$ — the emission a technology releases over the year |
| $`\mathit{AnnualEmissions}`$ | `AnnualEmissions` over $`\mathcal{R} \times \mathcal{E} \times \mathcal{Y}`$ — the emission the region releases over the year |
| $`\mathit{AnnualTechnologyEmissionsPenalty}`$ | `AnnualTechnologyEmissionsPenalty` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the undiscounted penalty on every emission of a technology in the year, E3 and E4 in osemosys.txt |
| $`\mathit{DiscountedCostOfEmissionsPenalty}`$ | `DiscountedCostOfEmissionsPenalty` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the discounted emissions penalty of a technology, a cost of the year |

#### Notation

| Symbol | Meaning |
|---|---|
| $`\mathrm{pos}(t)`$ | `position()` — the position of $`t`$, counted from $`0`$; $`t`$ is the label |
| $`\lvert \mathcal{T} \rvert`$ | the size of $`\mathcal{T}`$; $`\lvert \mathcal{T} \rvert - 1`$ is the last position |

#### Variable domains

**`NumberOfNewTechnologyUnits`**

```math
\mathit{NumberOfNewTechnologyUnits}_{r,t,y} \ge 0, \mathit{NumberOfNewTechnologyUnits}_{r,t,y} \in \mathbb{Z} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{CapacityOfOneTechnologyUnit}_{r,t,y} \neq 0
```

**`NewCapacity`**

```math
\mathit{NewCapacity}_{r,t,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`RateOfActivity`**

```math
\mathit{RateOfActivity}_{r,i,t,m,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ t \in \mathcal{T},\ m \in \mathcal{M},\ y \in \mathcal{Y} \,:\, \sum_{r' \in \mathcal{R},\ f \in \mathcal{F},\ y' \in \mathcal{Y}} \left( \mathrm{OutputActivityRatio}_{r',t,f,m,y'} \cdot \mathrm{OutputActivityRatio}_{r',t,f,m,y'} + \mathrm{InputActivityRatio}_{r',t,f,m,y'} \cdot \mathrm{InputActivityRatio}_{r',t,f,m,y'} \right) \neq 0 \vee \sum_{r' \in \mathcal{R},\ s \in \mathcal{S}} \left( \mathrm{TechnologyToStorage}_{r',t,s,m} + \mathrm{TechnologyFromStorage}_{r',t,s,m} \right) > 0 \vee \sum_{r' \in \mathcal{R},\ y' \in \mathcal{Y},\ e \in \mathcal{E}} \mathrm{EmissionActivityRatio}_{r',t,e,m,y'} \cdot \mathrm{EmissionActivityRatio}_{r',t,e,m,y'} \neq 0
```

**`UseAnnual`**

```math
\mathit{UseAnnual}_{r,f,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`Trade`**

```math
\mathit{Trade}_{r,g,i,f,y} \in \mathbb{R} \qquad \forall\, r \in \mathcal{R},\ g \in \mathcal{G},\ i \in \mathcal{I},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`NewStorageCapacity`**

```math
\mathit{NewStorageCapacity}_{r,s,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ y \in \mathcal{Y}
```

**`SalvageValueStorage`**

```math
\mathit{SalvageValueStorage}_{r,s,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ y \in \mathcal{Y}
```

**`StorageLevelYearStart`**

```math
\mathit{StorageLevelYearStart}_{r,s,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ y \in \mathcal{Y}
```

**`StorageLevelYearFinish`**

```math
\mathit{StorageLevelYearFinish}_{r,s,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ y \in \mathcal{Y}
```

**`StorageLevelSeasonStart`**

```math
\mathit{StorageLevelSeasonStart}_{r,s,a,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ y \in \mathcal{Y}
```

**`StorageLevelDayTypeStart`**

```math
\mathit{StorageLevelDayTypeStart}_{r,s,a,d,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ d \in \mathcal{D},\ y \in \mathcal{Y}
```

**`StorageLevelDayTypeFinish`**

```math
\mathit{StorageLevelDayTypeFinish}_{r,s,a,d,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ d \in \mathcal{D},\ y \in \mathcal{Y}
```

**`VariableOperatingCost`**

```math
\mathit{VariableOperatingCost}_{r,t,i,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`SalvageValue`**

```math
\mathit{SalvageValue}_{r,t,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`DiscountedSalvageValue`**

```math
\mathit{DiscountedSalvageValue}_{r,t,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`OperatingCost`**

```math
\mathit{OperatingCost}_{r,t,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`DiscountedTechnologyEmissionsPenalty`**

```math
\mathit{DiscountedTechnologyEmissionsPenalty}_{r,t,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`ModelPeriodEmissions`**

```math
\mathit{ModelPeriodEmissions}_{r,e} \ge 0 \qquad \forall\, r \in \mathcal{R},\ e \in \mathcal{E}
```

#### Definitions

**`Demand`**

```math
\mathrm{Demand}_{r,i,f,y} = \mathrm{SpecifiedAnnualDemand}_{r,f,y} \cdot \mathrm{SpecifiedDemandProfile}_{r,f,i,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`RateOfDemand`**

```math
\mathrm{RateOfDemand}_{r,i,f,y} = \frac{\mathrm{SpecifiedAnnualDemand}_{r,f,y} \cdot \mathrm{SpecifiedDemandProfile}_{r,f,i,y}}{\mathrm{YearSplit}_{i,y}} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`AccumulatedNewCapacity`**

```math
\mathit{AccumulatedNewCapacity}_{r,t,y} = \sum_{y' \in \mathcal{Y} \,:\, 0 \le y - y' < \mathrm{OperationalLife}} \mathit{NewCapacity}_{r,t,y'} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`TotalCapacityAnnual`**

```math
\mathit{TotalCapacityAnnual}_{r,t,y} = \mathit{AccumulatedNewCapacity}_{r,t,y} + \mathrm{ResidualCapacity}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`RateOfProductionByTechnologyByMode`**

```math
\mathit{RateOfProductionByTechnologyByMode}_{r,i,t,m,f,y} = \mathit{RateOfActivity}_{r,i,t,m,y} \cdot \mathrm{OutputActivityRatio}_{r,t,f,m,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ t \in \mathcal{T},\ m \in \mathcal{M},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`RateOfProductionByTechnology`**

```math
\mathit{RateOfProductionByTechnology}_{r,i,t,f,y} = \sum_{m \in \mathcal{M}} \mathit{RateOfActivity}_{r,i,t,m,y} \cdot \mathrm{OutputActivityRatio}_{r,t,f,m,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ t \in \mathcal{T},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`RateOfUseByTechnologyByMode`**

```math
\mathit{RateOfUseByTechnologyByMode}_{r,i,t,m,f,y} = \mathit{RateOfActivity}_{r,i,t,m,y} \cdot \mathrm{InputActivityRatio}_{r,t,f,m,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ t \in \mathcal{T},\ m \in \mathcal{M},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`RateOfUseByTechnology`**

```math
\mathit{RateOfUseByTechnology}_{r,i,t,f,y} = \sum_{m \in \mathcal{M}} \mathit{RateOfActivity}_{r,i,t,m,y} \cdot \mathrm{InputActivityRatio}_{r,t,f,m,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ t \in \mathcal{T},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`ProductionAnnual`**

```math
\mathit{ProductionAnnual}_{r,f,y} = \sum_{t \in \mathcal{T},\ i \in \mathcal{I}} \mathit{RateOfProductionByTechnology}_{r,i,t,f,y} \cdot \mathrm{YearSplit}_{i,y} \qquad \forall\, r \in \mathcal{R},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`OutflowEachTS`**

```math
\mathit{OutflowEachTS}_{r,i,f,y} = \mathrm{Demand}_{r,i,f,y} + \sum_{t \in \mathcal{T}} \mathit{RateOfUseByTechnology}_{r,i,t,f,y} \cdot \mathrm{YearSplit}_{i,y} + \mathit{OutflowEachTSOfTrade}_{r,i,f,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`OutflowAnnual`**

```math
\mathit{OutflowAnnual}_{r,f,y} = \sum_{t \in \mathcal{T},\ i \in \mathcal{I}} \mathit{RateOfUseByTechnology}_{r,i,t,f,y} \cdot \mathrm{YearSplit}_{i,y} + \mathrm{AccumulatedAnnualDemand}_{r,f,y} + \mathit{OutflowAnnualOfTrade}_{r,f,y} \qquad \forall\, r \in \mathcal{R},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`OutflowEachTSOfTrade`**

```math
\mathit{OutflowEachTSOfTrade}_{r,i,f,y} = \sum_{g \in \mathcal{G}} \mathit{Trade}_{r,g,i,f,y} \cdot \mathrm{TradeRoute}_{r,g,f,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`OutflowAnnualOfTrade`**

```math
\mathit{OutflowAnnualOfTrade}_{r,f,y} = \sum_{i \in \mathcal{I},\ g \in \mathcal{G}} \mathit{Trade}_{r,g,i,f,y} \cdot \mathrm{TradeRoute}_{r,g,f,y} \qquad \forall\, r \in \mathcal{R},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`TradeAnnual`**

```math
\mathit{TradeAnnual}_{r,g,f,y} = \sum_{i \in \mathcal{I}} \mathit{Trade}_{r,g,i,f,y} \qquad \forall\, r \in \mathcal{R},\ g \in \mathcal{G},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`TotalAnnualTechnologyActivityByMode`**

```math
\mathit{TotalAnnualTechnologyActivityByMode}_{r,t,m,y} = \sum_{i \in \mathcal{I}} \mathit{RateOfActivity}_{r,i,t,m,y} \cdot \mathrm{YearSplit}_{i,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ m \in \mathcal{M},\ y \in \mathcal{Y}
```

**`ProductionByTechnology`**

```math
\mathit{ProductionByTechnology}_{r,i,t,f,y} = \mathit{RateOfProductionByTechnology}_{r,i,t,f,y} \cdot \mathrm{YearSplit}_{i,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ t \in \mathcal{T},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`ProductionByTechnologyAnnual`**

```math
\mathit{ProductionByTechnologyAnnual}_{r,t,f,y} = \sum_{i \in \mathcal{I}} \mathit{RateOfProductionByTechnology}_{r,i,t,f,y} \cdot \mathrm{YearSplit}_{i,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`UseByTechnology`**

```math
\mathit{UseByTechnology}_{r,i,t,f,y} = \mathit{RateOfUseByTechnology}_{r,i,t,f,y} \cdot \mathrm{YearSplit}_{i,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ t \in \mathcal{T},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`DiscountFactorStorage`**

```math
\mathrm{DiscountFactorStorage}_{r,s,y} = \left( 1 + \mathrm{DiscountRateStorage}_{r,s} \right)^{\mathrm{YearsSinceStart}_{y}} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ y \in \mathcal{Y}
```

**`DiscountedCapitalInvestmentStorage`**

```math
\mathit{DiscountedCapitalInvestmentStorage}_{r,s,y} = \frac{\mathrm{CapitalCostStorage}_{r,s,y} \cdot \mathit{NewStorageCapacity}_{r,s,y}}{\mathrm{DiscountFactorStorage}_{r,s,y}} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ y \in \mathcal{Y}
```

**`RateOfStorageCharge`**

```math
\mathit{RateOfStorageCharge}_{r,s,a,d,l,y} = \sum_{t \in \mathcal{T},\ i \in \mathcal{I},\ m \in \mathcal{M}} \mathit{RateOfActivity}_{r,i,t,m,y} \cdot \mathrm{TechnologyToStorage}_{r,t,s,m} \cdot \mathrm{Conversionls}_{i,a} \cdot \mathrm{Conversionld}_{i,d} \cdot \mathrm{Conversionlh}_{i,l} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ d \in \mathcal{D},\ l \in \mathcal{L},\ y \in \mathcal{Y}
```

**`RateOfStorageDischarge`**

```math
\mathit{RateOfStorageDischarge}_{r,s,a,d,l,y} = \sum_{t \in \mathcal{T},\ i \in \mathcal{I},\ m \in \mathcal{M}} \mathit{RateOfActivity}_{r,i,t,m,y} \cdot \mathrm{TechnologyFromStorage}_{r,t,s,m} \cdot \mathrm{Conversionls}_{i,a} \cdot \mathrm{Conversionld}_{i,d} \cdot \mathrm{Conversionlh}_{i,l} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ d \in \mathcal{D},\ l \in \mathcal{L},\ y \in \mathcal{Y}
```

**`NetChargeWithinYear`**

```math
\mathit{NetChargeWithinYear}_{r,s,a,d,l,y} = \sum_{t \in \mathcal{T},\ i \in \mathcal{I},\ m \in \mathcal{M}} \mathit{RateOfActivity}_{r,i,t,m,y} \cdot \left( \mathrm{TechnologyToStorage}_{r,t,s,m} - \mathrm{TechnologyFromStorage}_{r,t,s,m} \right) \cdot \mathrm{YearSplit}_{i,y} \cdot \mathrm{Conversionls}_{i,a} \cdot \mathrm{Conversionld}_{i,d} \cdot \mathrm{Conversionlh}_{i,l} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ d \in \mathcal{D},\ l \in \mathcal{L},\ y \in \mathcal{Y}
```

**`NetChargeWithinDay`**

```math
\mathit{NetChargeWithinDay}_{r,s,a,d,l,y} = \left( \mathit{RateOfStorageCharge}_{r,s,a,d,l,y} - \mathit{RateOfStorageDischarge}_{r,s,a,d,l,y} \right) \cdot \mathrm{DaySplit}_{l,y} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ d \in \mathcal{D},\ l \in \mathcal{L},\ y \in \mathcal{Y}
```

**`StorageUpperLimit`**

```math
\mathit{StorageUpperLimit}_{r,s,y} = \sum_{y' \in \mathcal{Y} \,:\, 0 \le y - y' < \mathrm{OperationalLifeStorage}} \mathit{NewStorageCapacity}_{r,s,y'} + \mathrm{ResidualStorageCapacity}_{r,s,y} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ y \in \mathcal{Y}
```

**`StorageLowerLimit`**

```math
\mathit{StorageLowerLimit}_{r,s,y} = \mathrm{MinStorageCharge}_{r,s,y} \cdot \mathit{StorageUpperLimit}_{r,s,y} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ y \in \mathcal{Y}
```

**`DiscountedCostOfStorage`**

```math
\mathit{DiscountedCostOfStorage}_{r,y} = \sum_{s \in \mathcal{S}} \left( \frac{\mathrm{CapitalCostStorage}_{r,s,y} \cdot \mathit{NewStorageCapacity}_{r,s,y}}{\mathrm{DiscountFactorStorage}_{r,s,y}} + \frac{\mathit{SalvageValueStorage}_{r,s,y}}{\left( 1 + \mathrm{DiscountRateStorage}_{r,s} \right)^{\mathrm{YearsSinceStart}_{y} + \mathrm{YearsUntilEnd}_{y}}} \right) \qquad \forall\, r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`StorageLevelYearStartCarried`**

```math
\mathit{StorageLevelYearStartCarried}_{r,s,y} = \begin{cases} \mathrm{StorageLevelStart}_{r,s} & \text{if } \mathrm{pos}(y) = 0 \\ \mathit{StorageLevelYearStart}_{r,s,y - 1} + \sum_{a \in \mathcal{A},\ d \in \mathcal{D},\ l \in \mathcal{L}} \mathit{NetChargeWithinYear}_{r,s,a,d,l,y - 1} & \text{otherwise} \end{cases} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ y \in \mathcal{Y}
```

**`StorageLevelYearFinishCarried`**

```math
\mathit{StorageLevelYearFinishCarried}_{r,s,y} = \begin{cases} \mathit{StorageLevelYearStart}_{r,s,y} + \sum_{a \in \mathcal{A},\ d \in \mathcal{D},\ l \in \mathcal{L}} \mathit{NetChargeWithinYear}_{r,s,a,d,l,y} & \text{if } \mathrm{pos}(y) = \lvert \mathcal{Y} \rvert - 1 \\ \mathit{StorageLevelYearStart}_{r,s,y + 1} & \text{otherwise} \end{cases} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ y \in \mathcal{Y}
```

**`StorageLevelSeasonStartCarried`**

```math
\mathit{StorageLevelSeasonStartCarried}_{r,s,a,y} = \begin{cases} \mathit{StorageLevelYearStart}_{r,s,y} & \text{if } \mathrm{pos}(a) = 0 \\ \mathit{StorageLevelSeasonStart}_{r,s,a - 1,y} + \sum_{d \in \mathcal{D},\ l \in \mathcal{L}} \mathit{NetChargeWithinYear}_{r,s,a - 1,d,l,y} & \text{otherwise} \end{cases} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ y \in \mathcal{Y}
```

**`StorageLevelDayTypeStartCarried`**

```math
\mathit{StorageLevelDayTypeStartCarried}_{r,s,a,d,y} = \begin{cases} \mathit{StorageLevelSeasonStart}_{r,s,a,y} & \text{if } \mathrm{pos}(d) = 0 \\ \mathit{StorageLevelDayTypeStart}_{r,s,a,d - 1,y} + \sum_{l \in \mathcal{L}} \mathit{NetChargeWithinDay}_{r,s,a,d - 1,l,y} \cdot \mathrm{DaysInDayType}_{a,d - 1,y} & \text{otherwise} \end{cases} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ d \in \mathcal{D},\ y \in \mathcal{Y}
```

**`StorageLevelDayTypeFinishCarried`**

```math
\mathit{StorageLevelDayTypeFinishCarried}_{r,s,a,d,y} = \begin{cases} \mathit{StorageLevelYearFinish}_{r,s,y} & \text{if } \mathrm{pos}(a) = \lvert \mathcal{A} \rvert - 1 \wedge \mathrm{pos}(d) = \lvert \mathcal{D} \rvert - 1 \\ \mathit{StorageLevelSeasonStart}_{r,s,a + 1,y} & \text{if } \mathrm{pos}(a) \neq \lvert \mathcal{A} \rvert - 1 \wedge \mathrm{pos}(d) = \lvert \mathcal{D} \rvert - 1 \\ \mathit{StorageLevelDayTypeFinish}_{r,s,a,d + 1,y} - \left( \sum_{l \in \mathcal{L}} \mathit{NetChargeWithinDay}_{r,s,a,d + 1,l,y} \cdot \mathrm{DaysInDayType}_{a,d + 1,y} \right) & \text{otherwise} \end{cases} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ d \in \mathcal{D},\ y \in \mathcal{Y}
```

**`DiscountFactor`**

```math
\mathrm{DiscountFactor}_{r,y} = \left( 1 + \mathrm{DiscountRate}_{r} \right)^{\mathrm{YearsSinceStart}_{y}} \qquad \forall\, r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`DiscountFactorMid`**

```math
\mathrm{DiscountFactorMid}_{r,y} = \left( 1 + \mathrm{DiscountRate}_{r} \right)^{\mathrm{YearsSinceStart}_{y} + 0.5} \qquad \forall\, r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`CapitalRecoveryFactor`**

```math
\mathrm{CapitalRecoveryFactor}_{r,t} = \frac{1 - \left( 1 + \mathrm{DiscountRateIdv}_{r,t} \right)^{-1}}{1 - \left( 1 + \mathrm{DiscountRateIdv}_{r,t} \right)^{-\mathrm{OperationalLife}_{r,t}}} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T}
```

**`PvAnnuity`**

```math
\mathrm{PvAnnuity}_{r,t} = \frac{\left( 1 - \left( 1 + \mathrm{DiscountRate}_{r} \right)^{-\mathrm{OperationalLife}_{r,t}} \right) \cdot \left( 1 + \mathrm{DiscountRate}_{r} \right)}{\mathrm{DiscountRate}_{r}} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T}
```

**`CapitalInvestment`**

```math
\mathit{CapitalInvestment}_{r,t,y} = \mathrm{CapitalCost}_{r,t,y} \cdot \mathit{NewCapacity}_{r,t,y} \cdot \mathrm{CapitalRecoveryFactor}_{r,t} \cdot \mathrm{PvAnnuity}_{r,t} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`DiscountedCapitalInvestment`**

```math
\mathit{DiscountedCapitalInvestment}_{r,t,y} = \frac{\mathit{CapitalInvestment}_{r,t,y}}{\mathrm{DiscountFactor}_{r,y}} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`AnnualVariableOperatingCost`**

```math
\mathit{AnnualVariableOperatingCost}_{r,t,y} = \sum_{m \in \mathcal{M}} \mathit{TotalAnnualTechnologyActivityByMode}_{r,t,m,y} \cdot \mathrm{VariableCost}_{r,t,m,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`AnnualFixedOperatingCost`**

```math
\mathit{AnnualFixedOperatingCost}_{r,t,y} = \mathit{TotalCapacityAnnual}_{r,t,y} \cdot \mathrm{FixedCost}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`DiscountedOperatingCost`**

```math
\mathit{DiscountedOperatingCost}_{r,t,y} = \frac{\mathit{AnnualFixedOperatingCost}_{r,t,y} + \mathit{AnnualVariableOperatingCost}_{r,t,y}}{\mathrm{DiscountFactorMid}_{r,y}} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`DiscountedCostByTechnology`**

```math
\mathit{DiscountedCostByTechnology}_{r,t,y} = \frac{\mathit{AnnualFixedOperatingCost}_{r,t,y} + \mathit{AnnualVariableOperatingCost}_{r,t,y}}{\mathrm{DiscountFactorMid}_{r,y}} + \frac{\mathit{CapitalInvestment}_{r,t,y}}{\mathrm{DiscountFactor}_{r,y}} - \mathit{DiscountedSalvageValue}_{r,t,y} + \mathit{DiscountedCostOfEmissionsPenalty}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`TotalDiscountedCost`**

```math
\mathit{TotalDiscountedCost}_{r,y} = \sum_{t \in \mathcal{T}} \mathit{DiscountedCostByTechnology}_{r,t,y} + \mathit{DiscountedCostOfStorage}_{r,y} \qquad \forall\, r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`TotalTechnologyAnnualActivity`**

```math
\mathit{TotalTechnologyAnnualActivity}_{r,t,y} = \sum_{m \in \mathcal{M}} \mathit{TotalAnnualTechnologyActivityByMode}_{r,t,m,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`TotalTechnologyModelPeriodActivity`**

```math
\mathit{TotalTechnologyModelPeriodActivity}_{r,t} = \sum_{y \in \mathcal{Y}} \mathit{TotalTechnologyAnnualActivity}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T}
```

**`AnnualTechnologyEmissionByMode`**

```math
\mathit{AnnualTechnologyEmissionByMode}_{r,t,e,m,y} = \mathrm{EmissionActivityRatio}_{r,t,e,m,y} \cdot \mathit{TotalAnnualTechnologyActivityByMode}_{r,t,m,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ e \in \mathcal{E},\ m \in \mathcal{M},\ y \in \mathcal{Y}
```

**`AnnualTechnologyEmission`**

```math
\mathit{AnnualTechnologyEmission}_{r,t,e,y} = \sum_{m \in \mathcal{M}} \mathit{AnnualTechnologyEmissionByMode}_{r,t,e,m,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ e \in \mathcal{E},\ y \in \mathcal{Y}
```

**`AnnualEmissions`**

```math
\mathit{AnnualEmissions}_{r,e,y} = \sum_{t \in \mathcal{T}} \mathit{AnnualTechnologyEmission}_{r,t,e,y} \qquad \forall\, r \in \mathcal{R},\ e \in \mathcal{E},\ y \in \mathcal{Y}
```

**`AnnualTechnologyEmissionsPenalty`**

```math
\mathit{AnnualTechnologyEmissionsPenalty}_{r,t,y} = \sum_{e \in \mathcal{E}} \mathit{AnnualTechnologyEmission}_{r,t,e,y} \cdot \mathrm{EmissionsPenalty}_{r,e,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`DiscountedCostOfEmissionsPenalty`**

```math
\mathit{DiscountedCostOfEmissionsPenalty}_{r,t,y} = \mathit{DiscountedTechnologyEmissionsPenalty}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

#### Objective

```math
\min \sum_{r \in \mathcal{R},\ y \in \mathcal{Y}} \mathit{TotalDiscountedCost}_{r,y}
```

#### Subject to

**`CAa4_Constraint_Capacity`**

```math
\sum_{m \in \mathcal{M}} \mathit{RateOfActivity}_{r,i,t,m,y} \le \mathit{TotalCapacityAnnual}_{r,t,y} \cdot \mathrm{CapacityFactor}_{r,t,i,y} \cdot \mathrm{CapacityToActivityUnit}_{r,t} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`CAa5_TotalNewCapacity`**

```math
\mathrm{CapacityOfOneTechnologyUnit}_{r,t,y} \cdot \mathit{NumberOfNewTechnologyUnits}_{r,t,y} = \mathit{NewCapacity}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{CapacityOfOneTechnologyUnit}_{r,t,y} \neq 0
```

**`CAb1_PlannedMaintenance`**

```math
\sum_{i \in \mathcal{I},\ m \in \mathcal{M}} \mathit{RateOfActivity}_{r,i,t,m,y} \cdot \mathrm{YearSplit}_{i,y} \le \left( \sum_{i \in \mathcal{I}} \mathit{TotalCapacityAnnual}_{r,t,y} \cdot \mathrm{CapacityFactor}_{r,t,i,y} \cdot \mathrm{YearSplit}_{i,y} \right) \cdot \mathrm{AvailabilityFactor}_{r,t,y} \cdot \mathrm{CapacityToActivityUnit}_{r,t} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`EBa11_EnergyBalanceEachTS5`**

```math
\sum_{t \in \mathcal{T}} \mathit{RateOfProductionByTechnology}_{r,i,t,f,y} \cdot \mathrm{YearSplit}_{i,y} \ge \mathit{OutflowEachTS}_{r,i,f,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`EBb4_EnergyBalanceEachYear4`**

```math
\sum_{t \in \mathcal{T},\ i \in \mathcal{I}} \mathit{RateOfProductionByTechnology}_{r,i,t,f,y} \cdot \mathrm{YearSplit}_{i,y} \ge \mathit{OutflowAnnual}_{r,f,y} \qquad \forall\, r \in \mathcal{R},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`EBa10_EnergyBalanceEachTS4`**

```math
\mathit{Trade}_{r,g,i,f,y} = -\mathit{Trade}_{\mathrm{TradeReverse.reverse\_region}(r,\ g),\mathrm{TradeReverse.reverse\_partner}(r,\ g),i,f,y} \qquad \forall\, r \in \mathcal{R},\ g \in \mathcal{G},\ i \in \mathcal{I},\ f \in \mathcal{F},\ y \in \mathcal{Y} \,:\, \mathrm{TradeRoute}_{r,g,f,y} \neq 0
```

**`S5_and_S6_StorageLevelYearStart`**

```math
\mathit{StorageLevelYearStartCarried}_{r,s,y} = \mathit{StorageLevelYearStart}_{r,s,y} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ y \in \mathcal{Y}
```

**`S7_and_S8_StorageLevelYearFinish`**

```math
\mathit{StorageLevelYearFinishCarried}_{r,s,y} = \mathit{StorageLevelYearFinish}_{r,s,y} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ y \in \mathcal{Y}
```

**`S9_and_S10_StorageLevelSeasonStart`**

```math
\mathit{StorageLevelSeasonStartCarried}_{r,s,a,y} = \mathit{StorageLevelSeasonStart}_{r,s,a,y} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ y \in \mathcal{Y}
```

**`S11_and_S12_StorageLevelDayTypeStart`**

```math
\mathit{StorageLevelDayTypeStartCarried}_{r,s,a,d,y} = \mathit{StorageLevelDayTypeStart}_{r,s,a,d,y} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ d \in \mathcal{D},\ y \in \mathcal{Y}
```

**`S13_and_S14_and_S15_StorageLevelDayTypeFinish`**

```math
\mathit{StorageLevelDayTypeFinishCarried}_{r,s,a,d,y} = \mathit{StorageLevelDayTypeFinish}_{r,s,a,d,y} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ d \in \mathcal{D},\ y \in \mathcal{Y}
```

**`SC1_LowerLimit_BeginningOfDailyTimeBracketOfFirstInstanceOfDayTypeInFirstWeekConstraint`**

```math
0 \le \mathit{StorageLevelDayTypeStart}_{r,s,a,d,y} + \sum_{l' \in \mathcal{L} \,:\, 0 \le l - l' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{r,s,a,d,l',y} - \mathit{NetChargeWithinDay}_{r,s,a,d,l,y} - \mathit{StorageLowerLimit}_{r,s,y} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ d \in \mathcal{D},\ l \in \mathcal{L},\ y \in \mathcal{Y}
```

**`SC1_UpperLimit_BeginningOfDailyTimeBracketOfFirstInstanceOfDayTypeInFirstWeekConstraint`**

```math
\mathit{StorageLevelDayTypeStart}_{r,s,a,d,y} + \sum_{l' \in \mathcal{L} \,:\, 0 \le l - l' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{r,s,a,d,l',y} - \mathit{NetChargeWithinDay}_{r,s,a,d,l,y} - \mathit{StorageUpperLimit}_{r,s,y} \le 0 \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ d \in \mathcal{D},\ l \in \mathcal{L},\ y \in \mathcal{Y}
```

**`SC2_LowerLimit_EndOfDailyTimeBracketOfLastInstanceOfDayTypeInFirstWeekConstraint`**

```math
0 \le \mathit{StorageLevelDayTypeStart}_{r,s,a,d,y} - \left( \sum_{l' \in \mathcal{L}} \mathit{NetChargeWithinDay}_{r,s,a,d,l',y} - \left( \sum_{l' \in \mathcal{L} \,:\, 0 \le l - l' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{r,s,a,d,l',y} \right) \right) - \mathit{StorageLowerLimit}_{r,s,y} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ d \in \mathcal{D},\ l \in \mathcal{L},\ y \in \mathcal{Y} \,:\, \mathrm{pos}(d) > 0
```

**`SC2_UpperLimit_EndOfDailyTimeBracketOfLastInstanceOfDayTypeInFirstWeekConstraint`**

```math
\mathit{StorageLevelDayTypeStart}_{r,s,a,d,y} - \left( \sum_{l' \in \mathcal{L}} \mathit{NetChargeWithinDay}_{r,s,a,d,l',y} - \left( \sum_{l' \in \mathcal{L} \,:\, 0 \le l - l' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{r,s,a,d,l',y} \right) \right) - \mathit{StorageUpperLimit}_{r,s,y} \le 0 \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ d \in \mathcal{D},\ l \in \mathcal{L},\ y \in \mathcal{Y} \,:\, \mathrm{pos}(d) > 0
```

**`SC3_LowerLimit_EndOfDailyTimeBracketOfLastInstanceOfDayTypeInLastWeekConstraint`**

```math
0 \le \mathit{StorageLevelDayTypeFinish}_{r,s,a,d,y} - \left( \sum_{l' \in \mathcal{L}} \mathit{NetChargeWithinDay}_{r,s,a,d,l',y} - \left( \sum_{l' \in \mathcal{L} \,:\, 0 \le l - l' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{r,s,a,d,l',y} \right) \right) - \mathit{StorageLowerLimit}_{r,s,y} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ d \in \mathcal{D},\ l \in \mathcal{L},\ y \in \mathcal{Y}
```

**`SC3_UpperLimit_EndOfDailyTimeBracketOfLastInstanceOfDayTypeInLastWeekConstraint`**

```math
\mathit{StorageLevelDayTypeFinish}_{r,s,a,d,y} - \left( \sum_{l' \in \mathcal{L}} \mathit{NetChargeWithinDay}_{r,s,a,d,l',y} - \left( \sum_{l' \in \mathcal{L} \,:\, 0 \le l - l' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{r,s,a,d,l',y} \right) \right) - \mathit{StorageUpperLimit}_{r,s,y} \le 0 \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ d \in \mathcal{D},\ l \in \mathcal{L},\ y \in \mathcal{Y}
```

**`SC4_LowerLimit_BeginningOfDailyTimeBracketOfFirstInstanceOfDayTypeInLastWeekConstraint`**

```math
0 \le \mathit{StorageLevelDayTypeFinish}_{r,s,a,d - 1,y} + \sum_{l' \in \mathcal{L} \,:\, 0 \le l - l' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{r,s,a,d,l',y} - \mathit{NetChargeWithinDay}_{r,s,a,d,l,y} - \mathit{StorageLowerLimit}_{r,s,y} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ d \in \mathcal{D},\ l \in \mathcal{L},\ y \in \mathcal{Y} \,:\, \mathrm{pos}(d) > 0
```

**`SC4_UpperLimit_BeginningOfDailyTimeBracketOfFirstInstanceOfDayTypeInLastWeekConstraint`**

```math
\mathit{StorageLevelDayTypeFinish}_{r,s,a,d - 1,y} + \sum_{l' \in \mathcal{L} \,:\, 0 \le l - l' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{r,s,a,d,l',y} - \mathit{NetChargeWithinDay}_{r,s,a,d,l,y} - \mathit{StorageUpperLimit}_{r,s,y} \le 0 \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ d \in \mathcal{D},\ l \in \mathcal{L},\ y \in \mathcal{Y} \,:\, \mathrm{pos}(d) > 0
```

**`SC5_MaxChargeConstraint`**

```math
\mathit{RateOfStorageCharge}_{r,s,a,d,l,y} \le \mathrm{StorageMaxChargeRate}_{r,s} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ d \in \mathcal{D},\ l \in \mathcal{L},\ y \in \mathcal{Y}
```

**`SC6_MaxDischargeConstraint`**

```math
\mathit{RateOfStorageDischarge}_{r,s,a,d,l,y} \le \mathrm{StorageMaxDischargeRate}_{r,s} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ a \in \mathcal{A},\ d \in \mathcal{D},\ l \in \mathcal{L},\ y \in \mathcal{Y}
```

**`SI6_SalvageValueStorageAtEndOfPeriod1`**

```math
0 = \mathit{SalvageValueStorage}_{r,s,y} \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S},\ y \in \mathcal{Y} \,:\, \mathrm{OperationalLifeStorage}_{r,s} \le \mathrm{YearsUntilEnd}_{y}
```

**`SV1_SalvageValueAtEndOfPeriod1`**

```math
\mathit{SalvageValue}_{r,t,y} = \mathrm{CapitalCost}_{r,t,y} \cdot \mathit{NewCapacity}_{r,t,y} \cdot \mathrm{CapitalRecoveryFactor}_{r,t} \cdot \mathrm{PvAnnuity}_{r,t} \cdot \left( 1 - \frac{\left( 1 + \mathrm{DiscountRate}_{r} \right)^{\mathrm{YearsUntilEnd}_{y}} - 1}{\left( 1 + \mathrm{DiscountRate}_{r} \right)^{\mathrm{OperationalLife}_{r,t}} - 1} \right) \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{OperationalLife}_{r,t} > \mathrm{YearsUntilEnd}_{y} \wedge \mathrm{DiscountRate}_{r} > 0
```

**`SV2_SalvageValueAtEndOfPeriod2`**

```math
\mathit{SalvageValue}_{r,t,y} = \mathrm{CapitalCost}_{r,t,y} \cdot \mathit{NewCapacity}_{r,t,y} \cdot \mathrm{CapitalRecoveryFactor}_{r,t} \cdot \mathrm{PvAnnuity}_{r,t} \cdot \left( 1 - \frac{\mathrm{YearsUntilEnd}_{y}}{\mathrm{OperationalLife}_{r,t}} \right) \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{OperationalLife}_{r,t} > \mathrm{YearsUntilEnd}_{y} \wedge \mathrm{DiscountRate}_{r} = 0
```

**`SV3_SalvageValueAtEndOfPeriod3`**

```math
\mathit{SalvageValue}_{r,t,y} = 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{OperationalLife}_{r,t} \le \mathrm{YearsUntilEnd}_{y}
```

**`SV4_SalvageValueDiscountedToStartYear`**

```math
\mathit{DiscountedSalvageValue}_{r,t,y} = \frac{\mathit{SalvageValue}_{r,t,y}}{\left( 1 + \mathrm{DiscountRate}_{r} \right)^{\mathrm{YearsSinceStart}_{y} + \mathrm{YearsUntilEnd}_{y}}} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`TCC1_TotalAnnualMaxCapacityConstraint`**

```math
\mathit{TotalCapacityAnnual}_{r,t,y} \le \mathrm{TotalAnnualMaxCapacity}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{TotalAnnualMaxCapacity}_{r,t,y} \neq -1
```

**`TCC2_TotalAnnualMinCapacityConstraint`**

```math
\mathit{TotalCapacityAnnual}_{r,t,y} \ge \mathrm{TotalAnnualMinCapacity}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{TotalAnnualMinCapacity}_{r,t,y} > 0
```

**`NCC1_TotalAnnualMaxNewCapacityConstraint`**

```math
\mathit{NewCapacity}_{r,t,y} \le \mathrm{TotalAnnualMaxCapacityInvestment}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{TotalAnnualMaxCapacityInvestment}_{r,t,y} \neq -1
```

**`NCC2_TotalAnnualMinNewCapacityConstraint`**

```math
\mathit{NewCapacity}_{r,t,y} \ge \mathrm{TotalAnnualMinCapacityInvestment}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{TotalAnnualMinCapacityInvestment}_{r,t,y} > 0
```

**`AAC2_TotalAnnualTechnologyActivityUpperLimit`**

```math
\mathit{TotalTechnologyAnnualActivity}_{r,t,y} \le \mathrm{TotalTechnologyAnnualActivityUpperLimit}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{TotalTechnologyAnnualActivityUpperLimit}_{r,t,y} \neq -1
```

**`AAC3_TotalAnnualTechnologyActivityLowerLimit`**

```math
\mathit{TotalTechnologyAnnualActivity}_{r,t,y} \ge \mathrm{TotalTechnologyAnnualActivityLowerLimit}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{TotalTechnologyAnnualActivityLowerLimit}_{r,t,y} > 0
```

**`TAC2_TotalModelHorizonTechnologyActivityUpperLimit`**

```math
\mathit{TotalTechnologyModelPeriodActivity}_{r,t} \le \mathrm{TotalTechnologyModelPeriodActivityUpperLimit}_{r,t} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T} \,:\, \mathrm{TotalTechnologyModelPeriodActivityUpperLimit}_{r,t} \neq -1
```

**`TAC3_TotalModelHorizenTechnologyActivityLowerLimit`**

```math
\mathit{TotalTechnologyModelPeriodActivity}_{r,t} \ge \mathrm{TotalTechnologyModelPeriodActivityLowerLimit}_{r,t} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T} \,:\, \mathrm{TotalTechnologyModelPeriodActivityLowerLimit}_{r,t} > 0
```

**`RM3_ReserveMargin_Constraint`**

```math
\left( \sum_{t \in \mathcal{T},\ f \in \mathcal{F}} \mathit{RateOfProductionByTechnology}_{r,i,t,f,y} \cdot \mathrm{ReserveMarginTagFuel}_{r,f,y} \right) \cdot \mathrm{ReserveMargin}_{r,y} \le \sum_{t \in \mathcal{T}} \mathit{TotalCapacityAnnual}_{r,t,y} \cdot \mathrm{ReserveMarginTagTechnology}_{r,t,y} \cdot \mathrm{CapacityToActivityUnit}_{r,t} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`RE4_EnergyConstraint`**

```math
\mathrm{REMinProductionTarget}_{r,y} \cdot \left( \sum_{t \in \mathcal{T},\ i \in \mathcal{I},\ f \in \mathcal{F}} \mathit{RateOfProductionByTechnology}_{r,i,t,f,y} \cdot \mathrm{RETagFuel}_{r,f,y} \right) \le \sum_{t \in \mathcal{T},\ f \in \mathcal{F}} \mathit{ProductionByTechnologyAnnual}_{r,t,f,y} \cdot \mathrm{RETagTechnology}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`E5_DiscountedEmissionsPenaltyByTechnology`**

```math
\frac{\sum_{e \in \mathcal{E}} \mathit{AnnualTechnologyEmission}_{r,t,e,y} \cdot \mathrm{EmissionsPenalty}_{r,e,y}}{\left( 1 + \mathrm{DiscountRate}_{r} \right)^{\mathrm{YearsSinceStart}_{y} + 0.5}} = \mathit{DiscountedTechnologyEmissionsPenalty}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`E8_AnnualEmissionsLimit`**

```math
\mathit{AnnualEmissions}_{r,e,y} + \mathrm{AnnualExogenousEmission}_{r,e,y} \le \mathrm{AnnualEmissionLimit}_{r,e,y} \qquad \forall\, r \in \mathcal{R},\ e \in \mathcal{E},\ y \in \mathcal{Y} \,:\, \mathrm{AnnualEmissionLimit}_{r,e,y} \neq -1
```

**`E9_ModelPeriodEmissionsLimit`**

```math
\sum_{y \in \mathcal{Y}} \mathit{AnnualEmissions}_{r,e,y} + \mathrm{ModelPeriodExogenousEmission}_{r,e} \le \mathrm{ModelPeriodEmissionLimit}_{r,e} \qquad \forall\, r \in \mathcal{R},\ e \in \mathcal{E} \,:\, \mathrm{ModelPeriodEmissionLimit}_{r,e} \neq -1
```

#### Assumptions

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

**`storage_shares_are_non_negative`**

```math
\mathrm{TechnologyToStorage}_{r,t,s,m} \ge 0 \wedge \mathrm{TechnologyFromStorage}_{r,t,s,m} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ m \in \mathcal{M},\ s \in \mathcal{S}
```

**`operational_life_is_not_negative`**

```math
\mathrm{OperationalLife}_{r,t} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T}
```

**`trade_route_is_binary`**

```math
\mathrm{TradeRoute}_{r,g,f,y} = 0 \vee \mathrm{TradeRoute}_{r,g,f,y} = 1 \qquad \forall\, r \in \mathcal{R},\ f \in \mathcal{F},\ y \in \mathcal{Y},\ g \in \mathcal{G}
```

**`operational_life_storage_is_not_negative`**

```math
\mathrm{OperationalLifeStorage}_{r,s} \ge 0 \qquad \forall\, r \in \mathcal{R},\ s \in \mathcal{S}
```

**`conversion_ls_is_binary`**

```math
\mathrm{Conversionls}_{i,a} = 0 \vee \mathrm{Conversionls}_{i,a} = 1 \qquad \forall\, i \in \mathcal{I},\ a \in \mathcal{A}
```

**`conversion_ld_is_binary`**

```math
\mathrm{Conversionld}_{i,d} = 0 \vee \mathrm{Conversionld}_{i,d} = 1 \qquad \forall\, i \in \mathcal{I},\ d \in \mathcal{D}
```

**`conversion_lh_is_binary`**

```math
\mathrm{Conversionlh}_{i,l} = 0 \vee \mathrm{Conversionlh}_{i,l} = 1 \qquad \forall\, i \in \mathcal{I},\ l \in \mathcal{L}
```

**`capacity_investment_bounds_do_not_cross`**

```math
\mathrm{TotalAnnualMaxCapacityInvestment}_{r,t,y} \ge \mathrm{TotalAnnualMinCapacityInvestment}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{TotalAnnualMaxCapacityInvestment}_{r,t,y} \neq -1 \wedge \mathrm{TotalAnnualMinCapacityInvestment}_{r,t,y} \neq 0
```

**`annual_activity_limits_do_not_cross`**

```math
\mathrm{TotalTechnologyAnnualActivityUpperLimit}_{r,t,y} \ge \mathrm{TotalTechnologyAnnualActivityLowerLimit}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{TotalTechnologyAnnualActivityUpperLimit}_{r,t,y} \neq -1 \wedge \mathrm{TotalTechnologyAnnualActivityUpperLimit}_{r,t,y} \neq 0 \wedge \mathrm{TotalTechnologyAnnualActivityLowerLimit}_{r,t,y} \neq 0
```

**`residual_capacity_within_max_capacity`**

```math
\mathrm{TotalAnnualMaxCapacity}_{r,t,y} \ge \mathrm{ResidualCapacity}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{TotalAnnualMaxCapacity}_{r,t,y} \neq -1 \wedge \mathrm{ResidualCapacity}_{r,t,y} \neq 0
```

**`residual_and_min_investment_within_max_capacity`**

```math
\mathrm{TotalAnnualMaxCapacity}_{r,t,y} \ge \mathrm{ResidualCapacity}_{r,t,y} + \mathrm{TotalAnnualMinCapacityInvestment}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{TotalAnnualMaxCapacity}_{r,t,y} \neq -1 \wedge \mathrm{ResidualCapacity}_{r,t,y} \neq 0
```

**`max_capacity_can_meet_min_activity`**

```math
\left( \sum_{i \in \mathcal{I}} \mathrm{CapacityFactor}_{r,t,i,y} \cdot \mathrm{YearSplit}_{i,y} \right) \cdot \mathrm{TotalAnnualMaxCapacity}_{r,t,y} \cdot \mathrm{AvailabilityFactor}_{r,t,y} \cdot \mathrm{CapacityToActivityUnit}_{r,t} \ge \mathrm{TotalTechnologyAnnualActivityLowerLimit}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{TotalAnnualMaxCapacity}_{r,t,y} \neq 0 \wedge \mathrm{TotalAnnualMaxCapacity}_{r,t,y} \neq -1 \wedge \mathrm{TotalTechnologyAnnualActivityLowerLimit}_{r,t,y} \neq 0 \wedge \mathrm{AvailabilityFactor}_{r,t,y} \neq 0 \wedge \mathrm{CapacityToActivityUnit}_{r,t} \neq 0
```

**`model_period_activity_limit_covers_annual_limits`**

```math
\mathrm{TotalTechnologyModelPeriodActivityLowerLimit}_{r,t} \ge \sum_{y \in \mathcal{Y}} \mathrm{TotalTechnologyAnnualActivityLowerLimit}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T} \,:\, \mathrm{TotalTechnologyModelPeriodActivityLowerLimit}_{r,t} \neq 0
```

**`reserve_margin_tag_technology_is_a_share`**

```math
\mathrm{ReserveMarginTagTechnology}_{r,t,y} \ge 0 \wedge \mathrm{ReserveMarginTagTechnology}_{r,t,y} \le 1 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`reserve_margin_tag_fuel_is_binary`**

```math
\mathrm{ReserveMarginTagFuel}_{r,f,y} = 0 \vee \mathrm{ReserveMarginTagFuel}_{r,f,y} = 1 \qquad \forall\, r \in \mathcal{R},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`re_tag_technology_is_binary`**

```math
\mathrm{RETagTechnology}_{r,t,y} = 0 \vee \mathrm{RETagTechnology}_{r,t,y} = 1 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`re_tag_fuel_is_binary`**

```math
\mathrm{RETagFuel}_{r,f,y} = 0 \vee \mathrm{RETagFuel}_{r,f,y} = 1 \qquad \forall\, r \in \mathcal{R},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

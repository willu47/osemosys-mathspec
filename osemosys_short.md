OSeMOSYS SHORT, the Open Source energy MOdelling SYStem, translated from the GNU MathProg file osemosys\_short.txt. It finds the least discounted cost of meeting demand for fuels in every region, over the whole model period, by choosing new capacity, activity, storage and trade. It is the formulation of osemosys.txt with most intermediate variables substituted away: each one the otoole results read is a named expression here, with the name and dims of the variable it replaces, so it adds no column and no bound. Each constraint keeps the name it has in the MathProg file. Where the MathProg file computes a value from the coordinates of YEAR (`y - min(YEAR)`, `max(YEAR) - y`), the data supplies it as a parameter (YearsSinceStart, YearsUntilEnd), because an expression here cannot read a dimension's coordinates. A lag of one year, season or day type (`y-1`, `ls-1`, `ld-1`) is a shift of one position, so the file assumes, as OSeMOSYS does, that YEAR, SEASON and DAYTYPE are consecutive integers. The default values of OSeMOSYS parameters, such as -1 for "no limit", are data preparation: the data arrives with them filled in, as otoole writes it.

#### Sets

| Symbol | Meaning |
|---|---|
| $`\mathcal{R}`$ | index $`r`$ — `REGION` with $`\mathrm{TradeReverse}: \mathcal{R} \times \mathcal{E} \to \mathcal{R} \times \mathcal{E}`$ — regions, each balancing its own fuels |
| $`\mathcal{T}`$ | index $`t`$ — `TECHNOLOGY` — technologies, anything that converts, stores or delivers a fuel |
| $`\mathcal{I}`$ | index $`i`$ — `TIMESLICE` — the time slices a year is divided into |
| $`\mathcal{F}`$ | index $`f`$ — `FUEL` — fuels, energy carriers and energy services |
| $`\mathcal{Y}`$ | index $`y`$ — `YEAR` — years of the model period, consecutive integers |
| $`\mathcal{M}`$ | index $`m`$ — `MODE_OF_OPERATION` — the modes a technology runs in, each with its own input and output ratios |
| $`\mathcal{E}`$ | index $`e`$ — `_REGION` with $`\mathrm{TradeReverse}: \mathcal{R} \times \mathcal{E} \to \mathcal{R} \times \mathcal{E}`$ — the same labels as REGION, standing for the other end of a trade route — OSeMOSYS's `rr` |
| $`\mathcal{S}`$ | index $`s`$ — `SEASON` — seasons, consecutive integers in their chronological order |
| $`\mathcal{D}`$ | index $`d`$ — `DAYTYPE` — day types, consecutive integers in their chronological order |
| $`\mathcal{A}`$ | index $`a`$ — `DAILYTIMEBRACKET` — the brackets a day is divided into, integers in their chronological order |
| $`\mathcal{O}`$ | index $`o`$ — `STORAGE` — storage facilities |
| $`\mathcal{N}`$ | index $`n`$ — `EMISSION` — emissions, any output tracked and penalised or capped |

#### Parameters

| Symbol | Meaning |
|---|---|
| $`\mathrm{YearSplit}`$ | `YearSplit` over $`\mathcal{I} \times \mathcal{Y}`$ — the fraction of a year each time slice stands for |
| $`\mathrm{DiscountRate}`$ | `DiscountRate` over $`\mathcal{R}`$ — the region's discount rate |
| $`\mathrm{YearsSinceStart}`$ | `YearsSinceStart` over $`\mathcal{Y}`$ — years from the first year of the model period to this one, `y - min(YEAR)`, data prep |
| $`\mathrm{YearsUntilEnd}`$ | `YearsUntilEnd` over $`\mathcal{Y}`$ — years from this one to the end of the model period, this year included, `max(YEAR) - y + 1`, data prep. `YearsSinceStart + YearsUntilEnd` is the length of the model period in every year |
| $`\mathrm{OperationalLife}`$ | `OperationalLife` over $`\mathcal{R} \times \mathcal{T}`$ — the years a unit of new capacity stays in service |
| $`\mathrm{DepreciationMethod}`$ | `DepreciationMethod` over $`\mathcal{R}`$ — 1 for sinking-fund depreciation, 2 for straight-line depreciation |
| $`\mathrm{SpecifiedAnnualDemand}`$ | `SpecifiedAnnualDemand` over $`\mathcal{R} \times \mathcal{F} \times \mathcal{Y}`$ — the annual demand for a fuel that has to be met in every time slice |
| $`\mathrm{CapacityToActivityUnit}`$ | `CapacityToActivityUnit` over $`\mathcal{R} \times \mathcal{T}`$ — the activity one unit of capacity yields when run for a whole year |
| $`\mathrm{CapacityFactor}`$ | `CapacityFactor` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{I} \times \mathcal{Y}`$ — the most a unit of capacity can run in a time slice, per unit |
| $`\mathrm{AvailabilityFactor}`$ | `AvailabilityFactor` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the share of the year capacity is available, after planned maintenance |
| $`\mathrm{ResidualCapacity}`$ | `ResidualCapacity` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — capacity already installed before the model period, still in service |
| $`\mathrm{SpecifiedDemandProfile}`$ | `SpecifiedDemandProfile` over $`\mathcal{R} \times \mathcal{F} \times \mathcal{I} \times \mathcal{Y}`$ — the share of the annual specified demand falling in each time slice |
| $`\mathrm{CapacityOfOneTechnologyUnit}`$ | `CapacityOfOneTechnologyUnit` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the size of one unit where capacity is built in whole units; zero where it is continuous |
| $`\mathrm{AccumulatedAnnualDemand}`$ | `AccumulatedAnnualDemand` over $`\mathcal{R} \times \mathcal{F} \times \mathcal{Y}`$ — an annual demand for a fuel that may be met at any time of the year |
| $`\mathrm{InputActivityRatio}`$ | `InputActivityRatio` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{F} \times \mathcal{M} \times \mathcal{Y}`$ — fuel used per unit of activity in a mode |
| $`\mathrm{OutputActivityRatio}`$ | `OutputActivityRatio` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{F} \times \mathcal{M} \times \mathcal{Y}`$ — fuel produced per unit of activity in a mode |
| $`\mathrm{TradeRoute}`$ | `TradeRoute` over $`\mathcal{R} \times \mathcal{E} \times \mathcal{F} \times \mathcal{Y}`$ — one where fuel may be traded from the region to the other, zero elsewhere |
| $`\mathrm{DiscountRateStorage}`$ | `DiscountRateStorage` over $`\mathcal{R} \times \mathcal{O}`$ — the discount rate of a storage facility |
| $`\mathrm{DaySplit}`$ | `DaySplit` over $`\mathcal{A} \times \mathcal{Y}`$ — the fraction of a year one daily time bracket stands for |
| $`\mathrm{Conversionls}`$ | `Conversionls` over $`\mathcal{I} \times \mathcal{S}`$ — one where the time slice falls in the season, zero elsewhere |
| $`\mathrm{Conversionld}`$ | `Conversionld` over $`\mathcal{I} \times \mathcal{D}`$ — one where the time slice falls on the day type, zero elsewhere |
| $`\mathrm{Conversionlh}`$ | `Conversionlh` over $`\mathcal{I} \times \mathcal{A}`$ — one where the time slice falls in the daily time bracket, zero elsewhere |
| $`\mathrm{DaysInDayType}`$ | `DaysInDayType` over $`\mathcal{S} \times \mathcal{D} \times \mathcal{Y}`$ — how many days of the day type one week of the season holds |
| $`\mathrm{DailyTimeBracketCount}`$ | `DailyTimeBracketCount` (scalar) — how many daily time brackets there are, data prep — the width of a window that reaches back to the first bracket of the day from any other |
| $`\mathrm{TechnologyToStorage}`$ | `TechnologyToStorage` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{O} \times \mathcal{M}`$ — the share of a technology's activity in a mode that charges the storage |
| $`\mathrm{TechnologyFromStorage}`$ | `TechnologyFromStorage` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{O} \times \mathcal{M}`$ — the share of a technology's activity in a mode that discharges the storage |
| $`\mathrm{StorageLevelStart}`$ | `StorageLevelStart` over $`\mathcal{R} \times \mathcal{O}`$ — the storage level at the start of the first year |
| $`\mathrm{StorageMaxChargeRate}`$ | `StorageMaxChargeRate` over $`\mathcal{R} \times \mathcal{O}`$ — the highest rate the storage charges at |
| $`\mathrm{StorageMaxDischargeRate}`$ | `StorageMaxDischargeRate` over $`\mathcal{R} \times \mathcal{O}`$ — the highest rate the storage discharges at |
| $`\mathrm{MinStorageCharge}`$ | `MinStorageCharge` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{Y}`$ — the lowest storage level, as a share of the storage's capacity |
| $`\mathrm{OperationalLifeStorage}`$ | `OperationalLifeStorage` over $`\mathcal{R} \times \mathcal{O}`$ — the years new storage capacity stays in service |
| $`\mathrm{CapitalCostStorage}`$ | `CapitalCostStorage` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{Y}`$ — the cost of one unit of new storage capacity |
| $`\mathrm{ResidualStorageCapacity}`$ | `ResidualStorageCapacity` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{Y}`$ — storage capacity already installed before the model period |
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
| $`\mathrm{EmissionActivityRatio}`$ | `EmissionActivityRatio` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{N} \times \mathcal{M} \times \mathcal{Y}`$ — emission released per unit of activity in a mode |
| $`\mathrm{EmissionsPenalty}`$ | `EmissionsPenalty` over $`\mathcal{R} \times \mathcal{N} \times \mathcal{Y}`$ — the cost of one unit of emission |
| $`\mathrm{AnnualExogenousEmission}`$ | `AnnualExogenousEmission` over $`\mathcal{R} \times \mathcal{N} \times \mathcal{Y}`$ — emission released in a year by anything outside the model |
| $`\mathrm{AnnualEmissionLimit}`$ | `AnnualEmissionLimit` over $`\mathcal{R} \times \mathcal{N} \times \mathcal{Y}`$ — the most emission a year may release; -1 for no limit |
| $`\mathrm{ModelPeriodExogenousEmission}`$ | `ModelPeriodExogenousEmission` over $`\mathcal{R} \times \mathcal{N}`$ — emission released over the model period by anything outside the model |
| $`\mathrm{ModelPeriodEmissionLimit}`$ | `ModelPeriodEmissionLimit` over $`\mathcal{R} \times \mathcal{N}`$ — the most emission the model period may release; -1 for no limit |

#### Variables

| Symbol | Meaning |
|---|---|
| $`\mathit{NumberOfNewTechnologyUnits}`$ | `NumberOfNewTechnologyUnits` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — how many whole units are built in the year; it exists only where capacity comes in units, since nothing reads it anywhere else |
| $`\mathit{NewCapacity}`$ | `NewCapacity` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — capacity built in the year |
| $`\mathit{RateOfActivity}`$ | `RateOfActivity` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{T} \times \mathcal{M} \times \mathcal{Y}`$ — the rate a technology runs at in a mode, in a time slice |
| $`\mathit{UseAnnual}`$ | `UseAnnual` over $`\mathcal{R} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel used over the year; osemosys\_short.txt:243 declares it and no constraint reads it, since EBb4 writes the annual use out |
| $`\mathit{Trade}`$ | `Trade` over $`\mathcal{R} \times \mathcal{E} \times \mathcal{I} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel sent from the region to the other in a time slice; negative where it is received |
| $`\mathit{NewStorageCapacity}`$ | `NewStorageCapacity` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{Y}`$ — storage capacity built in the year |
| $`\mathit{SalvageValueStorage}`$ | `SalvageValueStorage` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{Y}`$ — what the storage capacity built in the year is still worth at the end of the model period |
| $`\mathit{StorageLevelYearStart}`$ | `StorageLevelYearStart` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{Y}`$ — the storage level at the start of the year |
| $`\mathit{StorageLevelYearFinish}`$ | `StorageLevelYearFinish` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{Y}`$ — the storage level at the end of the year |
| $`\mathit{StorageLevelSeasonStart}`$ | `StorageLevelSeasonStart` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{S} \times \mathcal{Y}`$ — the storage level at the start of the season |
| $`\mathit{StorageLevelDayTypeStart}`$ | `StorageLevelDayTypeStart` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{S} \times \mathcal{D} \times \mathcal{Y}`$ — the storage level at the start of the first day of the day type |
| $`\mathit{StorageLevelDayTypeFinish}`$ | `StorageLevelDayTypeFinish` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{S} \times \mathcal{D} \times \mathcal{Y}`$ — the storage level at the end of the last day of the day type |
| $`\mathit{DiscountedCapitalInvestment}`$ | `DiscountedCapitalInvestment` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the cost of the capacity built in the year, discounted to the first year; osemosys\_short.txt:265 declares it and no constraint reads it |
| $`\mathit{SalvageValue}`$ | `SalvageValue` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — what the capacity built in the year is still worth at the end of the model period |
| $`\mathit{DiscountedSalvageValue}`$ | `DiscountedSalvageValue` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the salvage value, discounted to the first year |
| $`\mathit{OperatingCost}`$ | `OperatingCost` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the undiscounted fixed and variable operating cost of the year; osemosys\_short.txt:269 declares it and no constraint reads it |
| $`\mathit{DiscountedTechnologyEmissionsPenalty}`$ | `DiscountedTechnologyEmissionsPenalty` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the emissions penalty of the year, discounted to the first year from mid-year |
| $`\mathit{ModelPeriodEmissions}`$ | `ModelPeriodEmissions` over $`\mathcal{R} \times \mathcal{N}`$ — the emission the region releases over the model period, exogenous emission included; osemosys\_short.txt:290 declares it and no constraint reads it |

#### Definitions

| Symbol | Meaning |
|---|---|
| $`\mathrm{Demand}`$ | `Demand` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel demanded in a time slice; osemosys\_short.txt:357 writes it out in EBa11, where osemosys.txt reaches it through RateOfDemand (EQ\_SpecifiedDemand, EBa9) |
| $`\mathrm{RateOfDemand}`$ | `RateOfDemand` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{F} \times \mathcal{Y}`$ — the rate a fuel is demanded at in a time slice, EQ\_SpecifiedDemand in osemosys.txt |
| $`\mathit{AccumulatedNewCapacity}`$ | `AccumulatedNewCapacity` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — new capacity built in the model period and still in service — MathProg's `sum{yy in YEAR: y-yy < OperationalLife && y-yy >= 0}`, CAa1 in osemosys.txt |
| $`\mathit{TotalCapacityAnnual}`$ | `TotalCapacityAnnual` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — all capacity in service in the year, CAa2 in osemosys.txt |
| $`\mathit{RateOfTotalActivity}`$ | `RateOfTotalActivity` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{I} \times \mathcal{Y}`$ — the rate a technology runs at in a time slice, over every mode, CAa3 in osemosys.txt |
| $`\mathit{RateOfProductionByTechnologyByMode}`$ | `RateOfProductionByTechnologyByMode` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{T} \times \mathcal{M} \times \mathcal{F} \times \mathcal{Y}`$ — the rate a technology produces a fuel at in a mode, EBa1 in osemosys.txt |
| $`\mathit{RateOfProductionByTechnology}`$ | `RateOfProductionByTechnology` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{T} \times \mathcal{F} \times \mathcal{Y}`$ — the rate a technology produces a fuel at, over every mode, EBa2 in osemosys.txt |
| $`\mathit{RateOfProduction}`$ | `RateOfProduction` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{F} \times \mathcal{Y}`$ — the rate a fuel is produced at, over every technology, EBa3 in osemosys.txt |
| $`\mathit{Production}`$ | `Production` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel produced in a time slice, EBa7 in osemosys.txt; it is zero for a fuel no technology produces, where osemosys.txt leaves it free |
| $`\mathit{RateOfUseByTechnologyByMode}`$ | `RateOfUseByTechnologyByMode` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{T} \times \mathcal{M} \times \mathcal{F} \times \mathcal{Y}`$ — the rate a technology uses a fuel at in a mode, EBa4 in osemosys.txt |
| $`\mathit{RateOfUseByTechnology}`$ | `RateOfUseByTechnology` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{T} \times \mathcal{F} \times \mathcal{Y}`$ — the rate a technology uses a fuel at, over every mode, EBa5 in osemosys.txt |
| $`\mathit{RateOfUse}`$ | `RateOfUse` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{F} \times \mathcal{Y}`$ — the rate a fuel is used at, over every technology, EBa6 in osemosys.txt |
| $`\mathit{Use}`$ | `Use` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel used in a time slice, EBa8 in osemosys.txt |
| $`\mathit{ProductionAnnual}`$ | `ProductionAnnual` over $`\mathcal{R} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel produced over the year, EBb1 in osemosys.txt |
| $`\mathit{OutflowEachTS}`$ | `OutflowEachTS` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel production has to cover in a time slice, demand and use, with every outflow another fragment adds to it |
| $`\mathit{OutflowAnnual}`$ | `OutflowAnnual` over $`\mathcal{R} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel production has to cover over the year, use and accumulated demand, with every outflow another fragment adds to it |
| $`\mathit{OutflowEachTSOfTrade}`$ | `OutflowEachTSOfTrade` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel the region sends to other regions in a time slice, less what it receives |
| $`\mathit{OutflowAnnualOfTrade}`$ | `OutflowAnnualOfTrade` over $`\mathcal{R} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel the region sends to other regions over the year, less what it receives |
| $`\mathit{TradeAnnual}`$ | `TradeAnnual` over $`\mathcal{R} \times \mathcal{E} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel sent from the region to the other over the year, EBb3 in osemosys.txt |
| $`\mathit{TotalAnnualTechnologyActivityByMode}`$ | `TotalAnnualTechnologyActivityByMode` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{M} \times \mathcal{Y}`$ — a technology's activity in a mode over the year, Acc3 in osemosys.txt |
| $`\mathit{ProductionByTechnology}`$ | `ProductionByTechnology` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{T} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel a technology produces in a time slice, Acc1 in osemosys.txt |
| $`\mathit{UseByTechnology}`$ | `UseByTechnology` over $`\mathcal{R} \times \mathcal{I} \times \mathcal{T} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel a technology uses in a time slice, Acc2 in osemosys.txt |
| $`\mathit{RateOfStorageCharge}`$ | `RateOfStorageCharge` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{S} \times \mathcal{D} \times \mathcal{A} \times \mathcal{Y}`$ — the rate the storage charges at in a daily time bracket, S1 in osemosys.txt; MathProg sums only where TechnologyToStorage \> 0, and a zero share adds nothing |
| $`\mathit{RateOfStorageDischarge}`$ | `RateOfStorageDischarge` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{S} \times \mathcal{D} \times \mathcal{A} \times \mathcal{Y}`$ — the rate the storage discharges at in a daily time bracket, S2 in osemosys.txt; MathProg sums only where TechnologyFromStorage \> 0, and a zero share adds nothing |
| $`\mathit{NetChargeWithinYear}`$ | `NetChargeWithinYear` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{S} \times \mathcal{D} \times \mathcal{A} \times \mathcal{Y}`$ — the net charge into the storage in a daily time bracket, over the year, as osemosys\_short.txt:380-388 write it out: the net charge of each time slice weighted by its own YearSplit. osemosys.txt (S3) weights the bracket's summed charge rate by each slice's YearSplit instead, which differs where several time slices map to one bracket. A conversion squared is the conversion, since conversions are binary |
| $`\mathit{NetChargeWithinDay}`$ | `NetChargeWithinDay` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{S} \times \mathcal{D} \times \mathcal{A} \times \mathcal{Y}`$ — the net charge into the storage in a daily time bracket, over one day, S4 in osemosys.txt |
| $`\mathit{AccumulatedNewStorageCapacity}`$ | `AccumulatedNewStorageCapacity` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{Y}`$ — new storage capacity built in the model period and still in service, SI3 in osemosys.txt |
| $`\mathit{StorageUpperLimit}`$ | `StorageUpperLimit` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{Y}`$ — the highest level the storage may hold, its capacity, SI1 in osemosys.txt |
| $`\mathit{StorageLowerLimit}`$ | `StorageLowerLimit` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{Y}`$ — the lowest level the storage may hold, SI2 in osemosys.txt |
| $`\mathit{CapitalInvestmentStorage}`$ | `CapitalInvestmentStorage` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{Y}`$ — the undiscounted cost of the storage capacity built in the year, SI4 in osemosys.txt |
| $`\mathrm{DiscountFactorStorage}`$ | `DiscountFactorStorage` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{Y}`$ — what one unit of storage cost at the start of the year is worth in the first year |
| $`\mathit{DiscountedCapitalInvestmentStorage}`$ | `DiscountedCapitalInvestmentStorage` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{Y}`$ — the cost of the storage capacity built in the year, discounted to the first year, SI5 in osemosys.txt |
| $`\mathit{TotalDiscountedStorageCost}`$ | `TotalDiscountedStorageCost` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{Y}`$ — the discounted cost of the storage, less its discounted salvage value, SI10 in osemosys.txt; `YearsSinceStart + YearsUntilEnd` is `max(YEAR) - min(YEAR) + 1` |
| $`\mathit{DiscountedCostOfStorage}`$ | `DiscountedCostOfStorage` over $`\mathcal{R} \times \mathcal{Y}`$ — the discounted cost of every storage facility in the region in the year |
| $`\mathit{StorageLevelYearStartCarried}`$ | `StorageLevelYearStartCarried` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{Y}`$ — the storage level a year starts with — the initial level, or where the previous year ended |
| $`\mathit{StorageLevelYearFinishCarried}`$ | `StorageLevelYearFinishCarried` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{Y}`$ — the storage level a year ends with — where the next year starts, or the last year's own balance |
| $`\mathit{StorageLevelSeasonStartCarried}`$ | `StorageLevelSeasonStartCarried` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{S} \times \mathcal{Y}`$ — the storage level a season starts with — where the year starts, or where the previous season ended |
| $`\mathit{StorageLevelDayTypeStartCarried}`$ | `StorageLevelDayTypeStartCarried` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{S} \times \mathcal{D} \times \mathcal{Y}`$ — the storage level a day type starts with — where the season starts, or where the previous day type ended |
| $`\mathit{StorageLevelDayTypeFinishCarried}`$ | `StorageLevelDayTypeFinishCarried` over $`\mathcal{R} \times \mathcal{O} \times \mathcal{S} \times \mathcal{D} \times \mathcal{Y}`$ — the storage level a day type ends with — where the year ends after the last day type of the last season, where the next season starts after the last day type of any other, and otherwise the next day type's finish less what that day type charges |
| $`\mathrm{DiscountFactor}`$ | `DiscountFactor` over $`\mathcal{R} \times \mathcal{Y}`$ — what one unit of cost at the start of the year is worth in the first year |
| $`\mathrm{DiscountFactorMid}`$ | `DiscountFactorMid` over $`\mathcal{R} \times \mathcal{Y}`$ — what one unit of cost in the middle of the year is worth in the first year |
| $`\mathrm{CapitalRecoveryFactor}`$ | `CapitalRecoveryFactor` over $`\mathcal{R} \times \mathcal{T}`$ — the share of a technology's capital cost paid each year over its operational life, at its own discount rate DiscountRateIdv |
| $`\mathrm{PvAnnuity}`$ | `PvAnnuity` over $`\mathcal{R} \times \mathcal{T}`$ — the present value of an annuity over a technology's operational life |
| $`\mathit{CapitalInvestment}`$ | `CapitalInvestment` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the undiscounted cost of the capacity built in the year; osemosys\_short.txt:264 declares it a variable no constraint reads, and its output table at osemosys\_short.txt:898-903 writes this formula |
| $`\mathit{AnnualVariableOperatingCost}`$ | `AnnualVariableOperatingCost` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the undiscounted variable operating cost of the year, OC1 in osemosys.txt |
| $`\mathit{AnnualFixedOperatingCost}`$ | `AnnualFixedOperatingCost` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the undiscounted fixed operating cost of the year, OC2 in osemosys.txt |
| $`\mathit{DiscountedOperatingCost}`$ | `DiscountedOperatingCost` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — the operating cost of the year, discounted to the first year from mid-year, OC4 in osemosys.txt |
| $`\mathit{TotalDiscountedCostByTechnology}`$ | `TotalDiscountedCostByTechnology` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — every discounted cost of a technology in the year, less its discounted salvage value, with every cost another fragment adds to it, TDC1 in osemosys.txt; the capital cost is written out, since DiscountedCapitalInvestment is a variable no constraint reads |
| $`\mathit{TotalDiscountedCost}`$ | `TotalDiscountedCost` over $`\mathcal{R} \times \mathcal{Y}`$ — every discounted cost of the region in the year, with every cost another fragment adds to it, TDC2 in osemosys.txt |
| $`\mathit{TotalTechnologyAnnualActivity}`$ | `TotalTechnologyAnnualActivity` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{Y}`$ — a technology's activity over the year, AAC1 in osemosys.txt |
| $`\mathit{TotalTechnologyModelPeriodActivity}`$ | `TotalTechnologyModelPeriodActivity` over $`\mathcal{R} \times \mathcal{T}`$ — a technology's activity over the model period, TAC1 in osemosys.txt |
| $`\mathit{ProductionByTechnologyAnnual}`$ | `ProductionByTechnologyAnnual` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{F} \times \mathcal{Y}`$ — the fuel a technology produces over the year, RE1 in osemosys.txt |
| $`\mathit{AnnualTechnologyEmissionByMode}`$ | `AnnualTechnologyEmissionByMode` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{N} \times \mathcal{M} \times \mathcal{Y}`$ — the emission a technology releases in a mode over the year, E1 in osemosys.txt |
| $`\mathit{AnnualTechnologyEmission}`$ | `AnnualTechnologyEmission` over $`\mathcal{R} \times \mathcal{T} \times \mathcal{N} \times \mathcal{Y}`$ — the emission a technology releases over the year, E2 in osemosys.txt |
| $`\mathit{AnnualEmissions}`$ | `AnnualEmissions` over $`\mathcal{R} \times \mathcal{N} \times \mathcal{Y}`$ — the emission the region releases over the year, E6 in osemosys.txt |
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
\mathit{RateOfActivity}_{r,i,t,m,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ t \in \mathcal{T},\ m \in \mathcal{M},\ y \in \mathcal{Y}
```

**`UseAnnual`**

```math
\mathit{UseAnnual}_{r,f,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`Trade`**

```math
\mathit{Trade}_{r,e,i,f,y} \in \mathbb{R} \qquad \forall\, r \in \mathcal{R},\ e \in \mathcal{E},\ i \in \mathcal{I},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`NewStorageCapacity`**

```math
\mathit{NewStorageCapacity}_{r,o,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ y \in \mathcal{Y}
```

**`SalvageValueStorage`**

```math
\mathit{SalvageValueStorage}_{r,o,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ y \in \mathcal{Y}
```

**`StorageLevelYearStart`**

```math
\mathit{StorageLevelYearStart}_{r,o,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ y \in \mathcal{Y}
```

**`StorageLevelYearFinish`**

```math
\mathit{StorageLevelYearFinish}_{r,o,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ y \in \mathcal{Y}
```

**`StorageLevelSeasonStart`**

```math
\mathit{StorageLevelSeasonStart}_{r,o,s,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ y \in \mathcal{Y}
```

**`StorageLevelDayTypeStart`**

```math
\mathit{StorageLevelDayTypeStart}_{r,o,s,d,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ d \in \mathcal{D},\ y \in \mathcal{Y}
```

**`StorageLevelDayTypeFinish`**

```math
\mathit{StorageLevelDayTypeFinish}_{r,o,s,d,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ d \in \mathcal{D},\ y \in \mathcal{Y}
```

**`DiscountedCapitalInvestment`**

```math
\mathit{DiscountedCapitalInvestment}_{r,t,y} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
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
\mathit{ModelPeriodEmissions}_{r,n} \ge 0 \qquad \forall\, r \in \mathcal{R},\ n \in \mathcal{N}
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

**`RateOfTotalActivity`**

```math
\mathit{RateOfTotalActivity}_{r,t,i,y} = \sum_{m \in \mathcal{M}} \mathit{RateOfActivity}_{r,i,t,m,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`RateOfProductionByTechnologyByMode`**

```math
\mathit{RateOfProductionByTechnologyByMode}_{r,i,t,m,f,y} = \mathit{RateOfActivity}_{r,i,t,m,y} \cdot \mathrm{OutputActivityRatio}_{r,t,f,m,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ t \in \mathcal{T},\ m \in \mathcal{M},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`RateOfProductionByTechnology`**

```math
\mathit{RateOfProductionByTechnology}_{r,i,t,f,y} = \sum_{m \in \mathcal{M}} \mathit{RateOfProductionByTechnologyByMode}_{r,i,t,m,f,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ t \in \mathcal{T},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`RateOfProduction`**

```math
\mathit{RateOfProduction}_{r,i,f,y} = \sum_{t \in \mathcal{T}} \mathit{RateOfProductionByTechnology}_{r,i,t,f,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`Production`**

```math
\mathit{Production}_{r,i,f,y} = \mathit{RateOfProduction}_{r,i,f,y} \cdot \mathrm{YearSplit}_{i,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`RateOfUseByTechnologyByMode`**

```math
\mathit{RateOfUseByTechnologyByMode}_{r,i,t,m,f,y} = \mathit{RateOfActivity}_{r,i,t,m,y} \cdot \mathrm{InputActivityRatio}_{r,t,f,m,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ t \in \mathcal{T},\ m \in \mathcal{M},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`RateOfUseByTechnology`**

```math
\mathit{RateOfUseByTechnology}_{r,i,t,f,y} = \sum_{m \in \mathcal{M}} \mathit{RateOfUseByTechnologyByMode}_{r,i,t,m,f,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ t \in \mathcal{T},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`RateOfUse`**

```math
\mathit{RateOfUse}_{r,i,f,y} = \sum_{t \in \mathcal{T}} \mathit{RateOfUseByTechnology}_{r,i,t,f,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`Use`**

```math
\mathit{Use}_{r,i,f,y} = \mathit{RateOfUse}_{r,i,f,y} \cdot \mathrm{YearSplit}_{i,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`ProductionAnnual`**

```math
\mathit{ProductionAnnual}_{r,f,y} = \sum_{i \in \mathcal{I}} \mathit{Production}_{r,i,f,y} \qquad \forall\, r \in \mathcal{R},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`OutflowEachTS`**

```math
\mathit{OutflowEachTS}_{r,i,f,y} = \mathrm{Demand}_{r,i,f,y} + \mathit{Use}_{r,i,f,y} + \mathit{OutflowEachTSOfTrade}_{r,i,f,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`OutflowAnnual`**

```math
\mathit{OutflowAnnual}_{r,f,y} = \sum_{i \in \mathcal{I}} \mathit{Use}_{r,i,f,y} + \mathrm{AccumulatedAnnualDemand}_{r,f,y} + \mathit{OutflowAnnualOfTrade}_{r,f,y} \qquad \forall\, r \in \mathcal{R},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`OutflowEachTSOfTrade`**

```math
\mathit{OutflowEachTSOfTrade}_{r,i,f,y} = \sum_{e \in \mathcal{E}} \mathit{Trade}_{r,e,i,f,y} \cdot \mathrm{TradeRoute}_{r,e,f,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`OutflowAnnualOfTrade`**

```math
\mathit{OutflowAnnualOfTrade}_{r,f,y} = \sum_{i \in \mathcal{I}} \mathit{OutflowEachTSOfTrade}_{r,i,f,y} \qquad \forall\, r \in \mathcal{R},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`TradeAnnual`**

```math
\mathit{TradeAnnual}_{r,e,f,y} = \sum_{i \in \mathcal{I}} \mathit{Trade}_{r,e,i,f,y} \qquad \forall\, r \in \mathcal{R},\ e \in \mathcal{E},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`TotalAnnualTechnologyActivityByMode`**

```math
\mathit{TotalAnnualTechnologyActivityByMode}_{r,t,m,y} = \sum_{i \in \mathcal{I}} \mathit{RateOfActivity}_{r,i,t,m,y} \cdot \mathrm{YearSplit}_{i,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ m \in \mathcal{M},\ y \in \mathcal{Y}
```

**`ProductionByTechnology`**

```math
\mathit{ProductionByTechnology}_{r,i,t,f,y} = \mathit{RateOfProductionByTechnology}_{r,i,t,f,y} \cdot \mathrm{YearSplit}_{i,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ t \in \mathcal{T},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`UseByTechnology`**

```math
\mathit{UseByTechnology}_{r,i,t,f,y} = \mathit{RateOfUseByTechnology}_{r,i,t,f,y} \cdot \mathrm{YearSplit}_{i,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ t \in \mathcal{T},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`RateOfStorageCharge`**

```math
\mathit{RateOfStorageCharge}_{r,o,s,d,a,y} = \sum_{i \in \mathcal{I}} \sum_{m \in \mathcal{M}} \sum_{t \in \mathcal{T}} \mathit{RateOfActivity}_{r,i,t,m,y} \cdot \mathrm{TechnologyToStorage}_{r,t,o,m} \cdot \mathrm{Conversionls}_{i,s} \cdot \mathrm{Conversionld}_{i,d} \cdot \mathrm{Conversionlh}_{i,a} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ d \in \mathcal{D},\ a \in \mathcal{A},\ y \in \mathcal{Y}
```

**`RateOfStorageDischarge`**

```math
\mathit{RateOfStorageDischarge}_{r,o,s,d,a,y} = \sum_{i \in \mathcal{I}} \sum_{m \in \mathcal{M}} \sum_{t \in \mathcal{T}} \mathit{RateOfActivity}_{r,i,t,m,y} \cdot \mathrm{TechnologyFromStorage}_{r,t,o,m} \cdot \mathrm{Conversionls}_{i,s} \cdot \mathrm{Conversionld}_{i,d} \cdot \mathrm{Conversionlh}_{i,a} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ d \in \mathcal{D},\ a \in \mathcal{A},\ y \in \mathcal{Y}
```

**`NetChargeWithinYear`**

```math
\mathit{NetChargeWithinYear}_{r,o,s,d,a,y} = \sum_{i \in \mathcal{I}} \left( \sum_{m \in \mathcal{M}} \sum_{t \in \mathcal{T}} \mathit{RateOfActivity}_{r,i,t,m,y} \cdot \mathrm{TechnologyToStorage}_{r,t,o,m} \cdot \mathrm{Conversionls}_{i,s} \cdot \mathrm{Conversionld}_{i,d} \cdot \mathrm{Conversionlh}_{i,a} - \left( \sum_{m \in \mathcal{M}} \sum_{t \in \mathcal{T}} \mathit{RateOfActivity}_{r,i,t,m,y} \cdot \mathrm{TechnologyFromStorage}_{r,t,o,m} \cdot \mathrm{Conversionls}_{i,s} \cdot \mathrm{Conversionld}_{i,d} \cdot \mathrm{Conversionlh}_{i,a} \right) \right) \cdot \mathrm{YearSplit}_{i,y} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ d \in \mathcal{D},\ a \in \mathcal{A},\ y \in \mathcal{Y}
```

**`NetChargeWithinDay`**

```math
\mathit{NetChargeWithinDay}_{r,o,s,d,a,y} = \left( \mathit{RateOfStorageCharge}_{r,o,s,d,a,y} - \mathit{RateOfStorageDischarge}_{r,o,s,d,a,y} \right) \cdot \mathrm{DaySplit}_{a,y} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ d \in \mathcal{D},\ a \in \mathcal{A},\ y \in \mathcal{Y}
```

**`AccumulatedNewStorageCapacity`**

```math
\mathit{AccumulatedNewStorageCapacity}_{r,o,y} = \sum_{y' \in \mathcal{Y} \,:\, 0 \le y - y' < \mathrm{OperationalLifeStorage}} \mathit{NewStorageCapacity}_{r,o,y'} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ y \in \mathcal{Y}
```

**`StorageUpperLimit`**

```math
\mathit{StorageUpperLimit}_{r,o,y} = \mathit{AccumulatedNewStorageCapacity}_{r,o,y} + \mathrm{ResidualStorageCapacity}_{r,o,y} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ y \in \mathcal{Y}
```

**`StorageLowerLimit`**

```math
\mathit{StorageLowerLimit}_{r,o,y} = \mathrm{MinStorageCharge}_{r,o,y} \cdot \mathit{StorageUpperLimit}_{r,o,y} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ y \in \mathcal{Y}
```

**`CapitalInvestmentStorage`**

```math
\mathit{CapitalInvestmentStorage}_{r,o,y} = \mathrm{CapitalCostStorage}_{r,o,y} \cdot \mathit{NewStorageCapacity}_{r,o,y} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ y \in \mathcal{Y}
```

**`DiscountFactorStorage`**

```math
\mathrm{DiscountFactorStorage}_{r,o,y} = \left( 1 + \mathrm{DiscountRateStorage}_{r,o} \right)^{\mathrm{YearsSinceStart}_{y}} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ y \in \mathcal{Y}
```

**`DiscountedCapitalInvestmentStorage`**

```math
\mathit{DiscountedCapitalInvestmentStorage}_{r,o,y} = \frac{\mathit{CapitalInvestmentStorage}_{r,o,y}}{\mathrm{DiscountFactorStorage}_{r,o,y}} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ y \in \mathcal{Y}
```

**`TotalDiscountedStorageCost`**

```math
\mathit{TotalDiscountedStorageCost}_{r,o,y} = \frac{\mathit{CapitalInvestmentStorage}_{r,o,y}}{\mathrm{DiscountFactorStorage}_{r,o,y}} - \frac{\mathit{SalvageValueStorage}_{r,o,y}}{\left( 1 + \mathrm{DiscountRateStorage}_{r,o} \right)^{\mathrm{YearsSinceStart}_{y} + \mathrm{YearsUntilEnd}_{y}}} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ y \in \mathcal{Y}
```

**`DiscountedCostOfStorage`**

```math
\mathit{DiscountedCostOfStorage}_{r,y} = \sum_{o \in \mathcal{O}} \mathit{TotalDiscountedStorageCost}_{r,o,y} \qquad \forall\, r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`StorageLevelYearStartCarried`**

```math
\mathit{StorageLevelYearStartCarried}_{r,o,y} = \begin{cases} \mathrm{StorageLevelStart}_{r,o} & \text{if } \mathrm{pos}(y) = 0 \\ \mathit{StorageLevelYearStart}_{r,o,y - 1} + \sum_{a \in \mathcal{A}} \sum_{d \in \mathcal{D}} \sum_{s \in \mathcal{S}} \mathit{NetChargeWithinYear}_{r,o,s,d,a,y - 1} & \text{otherwise} \end{cases} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ y \in \mathcal{Y}
```

**`StorageLevelYearFinishCarried`**

```math
\mathit{StorageLevelYearFinishCarried}_{r,o,y} = \begin{cases} \mathit{StorageLevelYearStart}_{r,o,y} + \sum_{a \in \mathcal{A}} \sum_{d \in \mathcal{D}} \sum_{s \in \mathcal{S}} \mathit{NetChargeWithinYear}_{r,o,s,d,a,y} & \text{if } \mathrm{pos}(y) = \lvert \mathcal{Y} \rvert - 1 \\ \mathit{StorageLevelYearStart}_{r,o,y + 1} & \text{otherwise} \end{cases} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ y \in \mathcal{Y}
```

**`StorageLevelSeasonStartCarried`**

```math
\mathit{StorageLevelSeasonStartCarried}_{r,o,s,y} = \begin{cases} \mathit{StorageLevelYearStart}_{r,o,y} & \text{if } \mathrm{pos}(s) = 0 \\ \mathit{StorageLevelSeasonStart}_{r,o,s - 1,y} + \sum_{a \in \mathcal{A}} \sum_{d \in \mathcal{D}} \mathit{NetChargeWithinYear}_{r,o,s - 1,d,a,y} & \text{otherwise} \end{cases} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ y \in \mathcal{Y}
```

**`StorageLevelDayTypeStartCarried`**

```math
\mathit{StorageLevelDayTypeStartCarried}_{r,o,s,d,y} = \begin{cases} \mathit{StorageLevelSeasonStart}_{r,o,s,y} & \text{if } \mathrm{pos}(d) = 0 \\ \mathit{StorageLevelDayTypeStart}_{r,o,s,d - 1,y} + \sum_{a \in \mathcal{A}} \mathit{NetChargeWithinDay}_{r,o,s,d - 1,a,y} \cdot \mathrm{DaysInDayType}_{s,d - 1,y} & \text{otherwise} \end{cases} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ d \in \mathcal{D},\ y \in \mathcal{Y}
```

**`StorageLevelDayTypeFinishCarried`**

```math
\mathit{StorageLevelDayTypeFinishCarried}_{r,o,s,d,y} = \begin{cases} \mathit{StorageLevelYearFinish}_{r,o,y} & \text{if } \mathrm{pos}(s) = \lvert \mathcal{S} \rvert - 1 \wedge \mathrm{pos}(d) = \lvert \mathcal{D} \rvert - 1 \\ \mathit{StorageLevelSeasonStart}_{r,o,s + 1,y} & \text{if } \mathrm{pos}(s) \neq \lvert \mathcal{S} \rvert - 1 \wedge \mathrm{pos}(d) = \lvert \mathcal{D} \rvert - 1 \\ \mathit{StorageLevelDayTypeFinish}_{r,o,s,d + 1,y} - \left( \sum_{a \in \mathcal{A}} \mathit{NetChargeWithinDay}_{r,o,s,d + 1,a,y} \cdot \mathrm{DaysInDayType}_{s,d + 1,y} \right) & \text{otherwise} \end{cases} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ d \in \mathcal{D},\ y \in \mathcal{Y}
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

**`TotalDiscountedCostByTechnology`**

```math
\mathit{TotalDiscountedCostByTechnology}_{r,t,y} = \mathit{DiscountedOperatingCost}_{r,t,y} + \frac{\mathrm{CapitalCost}_{r,t,y} \cdot \mathit{NewCapacity}_{r,t,y} \cdot \mathrm{CapitalRecoveryFactor}_{r,t} \cdot \mathrm{PvAnnuity}_{r,t}}{\mathrm{DiscountFactor}_{r,y}} - \mathit{DiscountedSalvageValue}_{r,t,y} + \mathit{DiscountedCostOfEmissionsPenalty}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`TotalDiscountedCost`**

```math
\mathit{TotalDiscountedCost}_{r,y} = \sum_{t \in \mathcal{T}} \mathit{TotalDiscountedCostByTechnology}_{r,t,y} + \mathit{DiscountedCostOfStorage}_{r,y} \qquad \forall\, r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`TotalTechnologyAnnualActivity`**

```math
\mathit{TotalTechnologyAnnualActivity}_{r,t,y} = \sum_{i \in \mathcal{I}} \mathit{RateOfTotalActivity}_{r,t,i,y} \cdot \mathrm{YearSplit}_{i,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`TotalTechnologyModelPeriodActivity`**

```math
\mathit{TotalTechnologyModelPeriodActivity}_{r,t} = \sum_{y \in \mathcal{Y}} \mathit{TotalTechnologyAnnualActivity}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T}
```

**`ProductionByTechnologyAnnual`**

```math
\mathit{ProductionByTechnologyAnnual}_{r,t,f,y} = \sum_{i \in \mathcal{I}} \mathit{ProductionByTechnology}_{r,i,t,f,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`AnnualTechnologyEmissionByMode`**

```math
\mathit{AnnualTechnologyEmissionByMode}_{r,t,n,m,y} = \mathrm{EmissionActivityRatio}_{r,t,n,m,y} \cdot \mathit{TotalAnnualTechnologyActivityByMode}_{r,t,m,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ n \in \mathcal{N},\ m \in \mathcal{M},\ y \in \mathcal{Y}
```

**`AnnualTechnologyEmission`**

```math
\mathit{AnnualTechnologyEmission}_{r,t,n,y} = \sum_{m \in \mathcal{M}} \mathit{AnnualTechnologyEmissionByMode}_{r,t,n,m,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ n \in \mathcal{N},\ y \in \mathcal{Y}
```

**`AnnualEmissions`**

```math
\mathit{AnnualEmissions}_{r,n,y} = \sum_{t \in \mathcal{T}} \mathit{AnnualTechnologyEmission}_{r,t,n,y} \qquad \forall\, r \in \mathcal{R},\ n \in \mathcal{N},\ y \in \mathcal{Y}
```

**`AnnualTechnologyEmissionsPenalty`**

```math
\mathit{AnnualTechnologyEmissionsPenalty}_{r,t,y} = \sum_{n \in \mathcal{N}} \mathit{AnnualTechnologyEmission}_{r,t,n,y} \cdot \mathrm{EmissionsPenalty}_{r,n,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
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
\mathit{RateOfTotalActivity}_{r,t,i,y} \le \mathit{TotalCapacityAnnual}_{r,t,y} \cdot \mathrm{CapacityFactor}_{r,t,i,y} \cdot \mathrm{CapacityToActivityUnit}_{r,t} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`CAa5_TotalNewCapacity`**

```math
\mathrm{CapacityOfOneTechnologyUnit}_{r,t,y} \cdot \mathit{NumberOfNewTechnologyUnits}_{r,t,y} = \mathit{NewCapacity}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{CapacityOfOneTechnologyUnit}_{r,t,y} \neq 0
```

**`CAb1_PlannedMaintenance`**

```math
\sum_{i \in \mathcal{I}} \mathit{RateOfTotalActivity}_{r,t,i,y} \cdot \mathrm{YearSplit}_{i,y} \le \left( \sum_{i \in \mathcal{I}} \mathit{TotalCapacityAnnual}_{r,t,y} \cdot \mathrm{CapacityFactor}_{r,t,i,y} \cdot \mathrm{YearSplit}_{i,y} \right) \cdot \mathrm{AvailabilityFactor}_{r,t,y} \cdot \mathrm{CapacityToActivityUnit}_{r,t} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`EBa11_EnergyBalanceEachTS5`**

```math
\mathit{Production}_{r,i,f,y} \ge \mathit{OutflowEachTS}_{r,i,f,y} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`EBb4_EnergyBalanceEachYear4`**

```math
\sum_{i \in \mathcal{I}} \mathit{Production}_{r,i,f,y} \ge \mathit{OutflowAnnual}_{r,f,y} \qquad \forall\, r \in \mathcal{R},\ f \in \mathcal{F},\ y \in \mathcal{Y}
```

**`EBa10_EnergyBalanceEachTS4`**

```math
\mathit{Trade}_{r,e,i,f,y} = -\mathit{Trade}_{\mathrm{TradeReverse.reverse\_region}(r,\ e),\mathrm{TradeReverse.reverse\_partner}(r,\ e),i,f,y} \qquad \forall\, r \in \mathcal{R},\ e \in \mathcal{E},\ i \in \mathcal{I},\ f \in \mathcal{F},\ y \in \mathcal{Y} \,:\, \mathrm{TradeRoute}_{r,e,f,y} \neq 0
```

**`S5_and_S6_StorageLevelYearStart`**

```math
\mathit{StorageLevelYearStartCarried}_{r,o,y} = \mathit{StorageLevelYearStart}_{r,o,y} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ y \in \mathcal{Y}
```

**`S7_and_S8_StorageLevelYearFinish`**

```math
\mathit{StorageLevelYearFinishCarried}_{r,o,y} = \mathit{StorageLevelYearFinish}_{r,o,y} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ y \in \mathcal{Y}
```

**`S9_and_S10_StorageLevelSeasonStart`**

```math
\mathit{StorageLevelSeasonStartCarried}_{r,o,s,y} = \mathit{StorageLevelSeasonStart}_{r,o,s,y} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ y \in \mathcal{Y}
```

**`S11_and_S12_StorageLevelDayTypeStart`**

```math
\mathit{StorageLevelDayTypeStartCarried}_{r,o,s,d,y} = \mathit{StorageLevelDayTypeStart}_{r,o,s,d,y} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ d \in \mathcal{D},\ y \in \mathcal{Y}
```

**`S13_and_S14_and_S15_StorageLevelDayTypeFinish`**

```math
\mathit{StorageLevelDayTypeFinishCarried}_{r,o,s,d,y} = \mathit{StorageLevelDayTypeFinish}_{r,o,s,d,y} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ d \in \mathcal{D},\ y \in \mathcal{Y}
```

**`SC1_LowerLimit_BeginningOfDailyTimeBracketOfFirstInstanceOfDayTypeInFirstWeekConstraint`**

```math
0 \le \mathit{StorageLevelDayTypeStart}_{r,o,s,d,y} + \sum_{a' \in \mathcal{A} \,:\, 0 \le a - a' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{r,o,s,d,a',y} - \mathit{NetChargeWithinDay}_{r,o,s,d,a,y} - \mathit{StorageLowerLimit}_{r,o,y} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ d \in \mathcal{D},\ a \in \mathcal{A},\ y \in \mathcal{Y}
```

**`SC1_UpperLimit_BeginningOfDailyTimeBracketOfFirstInstanceOfDayTypeInFirstWeekConstraint`**

```math
\mathit{StorageLevelDayTypeStart}_{r,o,s,d,y} + \sum_{a' \in \mathcal{A} \,:\, 0 \le a - a' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{r,o,s,d,a',y} - \mathit{NetChargeWithinDay}_{r,o,s,d,a,y} - \mathit{StorageUpperLimit}_{r,o,y} \le 0 \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ d \in \mathcal{D},\ a \in \mathcal{A},\ y \in \mathcal{Y}
```

**`SC2_LowerLimit_EndOfDailyTimeBracketOfLastInstanceOfDayTypeInFirstWeekConstraint`**

```math
0 \le \mathit{StorageLevelDayTypeStart}_{r,o,s,d,y} - \left( \sum_{a' \in \mathcal{A}} \mathit{NetChargeWithinDay}_{r,o,s,d - 1,a',y} - \left( \sum_{a' \in \mathcal{A} \,:\, 0 \le a - a' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{r,o,s,d - 1,a',y} \right) \right) - \mathit{StorageLowerLimit}_{r,o,y} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ d \in \mathcal{D},\ a \in \mathcal{A},\ y \in \mathcal{Y} \,:\, \mathrm{pos}(d) > 0
```

**`SC2_UpperLimit_EndOfDailyTimeBracketOfLastInstanceOfDayTypeInFirstWeekConstraint`**

```math
\mathit{StorageLevelDayTypeStart}_{r,o,s,d,y} - \left( \sum_{a' \in \mathcal{A}} \mathit{NetChargeWithinDay}_{r,o,s,d - 1,a',y} - \left( \sum_{a' \in \mathcal{A} \,:\, 0 \le a - a' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{r,o,s,d - 1,a',y} \right) \right) - \mathit{StorageUpperLimit}_{r,o,y} \le 0 \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ d \in \mathcal{D},\ a \in \mathcal{A},\ y \in \mathcal{Y} \,:\, \mathrm{pos}(d) > 0
```

**`SC3_LowerLimit_EndOfDailyTimeBracketOfLastInstanceOfDayTypeInLastWeekConstraint`**

```math
0 \le \mathit{StorageLevelDayTypeFinish}_{r,o,s,d,y} - \left( \sum_{a' \in \mathcal{A}} \mathit{NetChargeWithinDay}_{r,o,s,d,a',y} - \left( \sum_{a' \in \mathcal{A} \,:\, 0 \le a - a' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{r,o,s,d,a',y} \right) \right) - \mathit{StorageLowerLimit}_{r,o,y} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ d \in \mathcal{D},\ a \in \mathcal{A},\ y \in \mathcal{Y}
```

**`SC3_UpperLimit_EndOfDailyTimeBracketOfLastInstanceOfDayTypeInLastWeekConstraint`**

```math
\mathit{StorageLevelDayTypeFinish}_{r,o,s,d,y} - \left( \sum_{a' \in \mathcal{A}} \mathit{NetChargeWithinDay}_{r,o,s,d,a',y} - \left( \sum_{a' \in \mathcal{A} \,:\, 0 \le a - a' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{r,o,s,d,a',y} \right) \right) - \mathit{StorageUpperLimit}_{r,o,y} \le 0 \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ d \in \mathcal{D},\ a \in \mathcal{A},\ y \in \mathcal{Y}
```

**`SC4_LowerLimit_BeginningOfDailyTimeBracketOfFirstInstanceOfDayTypeInLastWeekConstraint`**

```math
0 \le \mathit{StorageLevelDayTypeFinish}_{r,o,s,d - 1,y} + \sum_{a' \in \mathcal{A} \,:\, 0 \le a - a' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{r,o,s,d,a',y} - \mathit{NetChargeWithinDay}_{r,o,s,d,a,y} - \mathit{StorageLowerLimit}_{r,o,y} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ d \in \mathcal{D},\ a \in \mathcal{A},\ y \in \mathcal{Y} \,:\, \mathrm{pos}(d) > 0
```

**`SC4_UpperLimit_BeginningOfDailyTimeBracketOfFirstInstanceOfDayTypeInLastWeekConstraint`**

```math
\mathit{StorageLevelDayTypeFinish}_{r,o,s,d - 1,y} + \sum_{a' \in \mathcal{A} \,:\, 0 \le a - a' < \mathrm{DailyTimeBracketCount}} \mathit{NetChargeWithinDay}_{r,o,s,d,a',y} - \mathit{NetChargeWithinDay}_{r,o,s,d,a,y} - \mathit{StorageUpperLimit}_{r,o,y} \le 0 \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ d \in \mathcal{D},\ a \in \mathcal{A},\ y \in \mathcal{Y} \,:\, \mathrm{pos}(d) > 0
```

**`SC5_MaxChargeConstraint`**

```math
\mathit{RateOfStorageCharge}_{r,o,s,d,a,y} \le \mathrm{StorageMaxChargeRate}_{r,o} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ d \in \mathcal{D},\ a \in \mathcal{A},\ y \in \mathcal{Y}
```

**`SC6_MaxDischargeConstraint`**

```math
\mathit{RateOfStorageDischarge}_{r,o,s,d,a,y} \le \mathrm{StorageMaxDischargeRate}_{r,o} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ s \in \mathcal{S},\ d \in \mathcal{D},\ a \in \mathcal{A},\ y \in \mathcal{Y}
```

**`SI6_SalvageValueStorageAtEndOfPeriod1`**

```math
0 = \mathit{SalvageValueStorage}_{r,o,y} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ y \in \mathcal{Y} \,:\, \mathrm{OperationalLifeStorage}_{r,o} \le \mathrm{YearsUntilEnd}_{y}
```

**`SI7_SalvageValueStorageAtEndOfPeriod2`**

```math
\mathit{CapitalInvestmentStorage}_{r,o,y} \cdot \left( 1 - \frac{\mathrm{YearsUntilEnd}_{y}}{\mathrm{OperationalLifeStorage}_{r,o}} \right) = \mathit{SalvageValueStorage}_{r,o,y} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ y \in \mathcal{Y} \,:\, \mathrm{DepreciationMethod}_{r} = 1 \wedge \mathrm{OperationalLifeStorage}_{r,o} > \mathrm{YearsUntilEnd}_{y} \wedge \mathrm{DiscountRateStorage}_{r,o} = 0 \vee \mathrm{DepreciationMethod}_{r} = 2 \wedge \mathrm{OperationalLifeStorage}_{r,o} > \mathrm{YearsUntilEnd}_{y}
```

**`SI8_SalvageValueStorageAtEndOfPeriod3`**

```math
\mathit{CapitalInvestmentStorage}_{r,o,y} \cdot \left( 1 - \frac{\left( 1 + \mathrm{DiscountRateStorage}_{r,o} \right)^{\mathrm{YearsUntilEnd}_{y}} - 1}{\left( 1 + \mathrm{DiscountRateStorage}_{r,o} \right)^{\mathrm{OperationalLifeStorage}_{r,o}} - 1} \right) = \mathit{SalvageValueStorage}_{r,o,y} \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O},\ y \in \mathcal{Y} \,:\, \mathrm{DepreciationMethod}_{r} = 1 \wedge \mathrm{OperationalLifeStorage}_{r,o} > \mathrm{YearsUntilEnd}_{y} \wedge \mathrm{DiscountRateStorage}_{r,o} > 0
```

**`SV1_SalvageValueAtEndOfPeriod1`**

```math
\mathit{SalvageValue}_{r,t,y} = \mathrm{CapitalCost}_{r,t,y} \cdot \mathit{NewCapacity}_{r,t,y} \cdot \mathrm{CapitalRecoveryFactor}_{r,t} \cdot \mathrm{PvAnnuity}_{r,t} \cdot \left( 1 - \frac{\left( 1 + \mathrm{DiscountRate}_{r} \right)^{\mathrm{YearsUntilEnd}_{y}} - 1}{\left( 1 + \mathrm{DiscountRate}_{r} \right)^{\mathrm{OperationalLife}_{r,t}} - 1} \right) \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{DepreciationMethod}_{r} = 1 \wedge \mathrm{OperationalLife}_{r,t} > \mathrm{YearsUntilEnd}_{y} \wedge \mathrm{DiscountRate}_{r} > 0
```

**`SV2_SalvageValueAtEndOfPeriod2`**

```math
\mathit{SalvageValue}_{r,t,y} = \mathrm{CapitalCost}_{r,t,y} \cdot \mathit{NewCapacity}_{r,t,y} \cdot \mathrm{CapitalRecoveryFactor}_{r,t} \cdot \mathrm{PvAnnuity}_{r,t} \cdot \left( 1 - \frac{\mathrm{YearsUntilEnd}_{y}}{\mathrm{OperationalLife}_{r,t}} \right) \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y} \,:\, \mathrm{DepreciationMethod}_{r} = 1 \wedge \mathrm{OperationalLife}_{r,t} > \mathrm{YearsUntilEnd}_{y} \wedge \mathrm{DiscountRate}_{r} = 0 \vee \mathrm{DepreciationMethod}_{r} = 2 \wedge \mathrm{OperationalLife}_{r,t} > \mathrm{YearsUntilEnd}_{y}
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
\left( \sum_{f \in \mathcal{F}} \mathit{RateOfProduction}_{r,i,f,y} \cdot \mathrm{ReserveMarginTagFuel}_{r,f,y} \right) \cdot \mathrm{ReserveMargin}_{r,y} \le \sum_{t \in \mathcal{T}} \mathit{TotalCapacityAnnual}_{r,t,y} \cdot \mathrm{ReserveMarginTagTechnology}_{r,t,y} \cdot \mathrm{CapacityToActivityUnit}_{r,t} \qquad \forall\, r \in \mathcal{R},\ i \in \mathcal{I},\ y \in \mathcal{Y}
```

**`RE4_EnergyConstraint`**

```math
\mathrm{REMinProductionTarget}_{r,y} \cdot \left( \sum_{f \in \mathcal{F}} \sum_{i \in \mathcal{I}} \mathit{RateOfProduction}_{r,i,f,y} \cdot \mathrm{YearSplit}_{i,y} \cdot \mathrm{RETagFuel}_{r,f,y} \right) \le \sum_{f \in \mathcal{F}} \sum_{t \in \mathcal{T}} \mathit{ProductionByTechnologyAnnual}_{r,t,f,y} \cdot \mathrm{RETagTechnology}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ y \in \mathcal{Y}
```

**`E5_DiscountedEmissionsPenaltyByTechnology`**

```math
\frac{\sum_{n \in \mathcal{N}} \mathit{AnnualTechnologyEmission}_{r,t,n,y} \cdot \mathrm{EmissionsPenalty}_{r,n,y}}{\left( 1 + \mathrm{DiscountRate}_{r} \right)^{\mathrm{YearsSinceStart}_{y} + 0.5}} = \mathit{DiscountedTechnologyEmissionsPenalty}_{r,t,y} \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ y \in \mathcal{Y}
```

**`E8_AnnualEmissionsLimit`**

```math
\mathit{AnnualEmissions}_{r,n,y} + \mathrm{AnnualExogenousEmission}_{r,n,y} \le \mathrm{AnnualEmissionLimit}_{r,n,y} \qquad \forall\, r \in \mathcal{R},\ n \in \mathcal{N},\ y \in \mathcal{Y} \,:\, \mathrm{AnnualEmissionLimit}_{r,n,y} \neq -1
```

**`E9_ModelPeriodEmissionsLimit`**

```math
\sum_{y \in \mathcal{Y}} \mathit{AnnualEmissions}_{r,n,y} + \mathrm{ModelPeriodExogenousEmission}_{r,n} \le \mathrm{ModelPeriodEmissionLimit}_{r,n} \qquad \forall\, r \in \mathcal{R},\ n \in \mathcal{N} \,:\, \mathrm{ModelPeriodEmissionLimit}_{r,n} \neq -1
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

**`operational_life_is_not_negative`**

```math
\mathrm{OperationalLife}_{r,t} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T}
```

**`trade_route_is_binary`**

```math
\mathrm{TradeRoute}_{r,e,f,y} = 0 \vee \mathrm{TradeRoute}_{r,e,f,y} = 1 \qquad \forall\, r \in \mathcal{R},\ f \in \mathcal{F},\ y \in \mathcal{Y},\ e \in \mathcal{E}
```

**`operational_life_storage_is_not_negative`**

```math
\mathrm{OperationalLifeStorage}_{r,o} \ge 0 \qquad \forall\, r \in \mathcal{R},\ o \in \mathcal{O}
```

**`storage_shares_are_non_negative`**

```math
\mathrm{TechnologyToStorage}_{r,t,o,m} \ge 0 \wedge \mathrm{TechnologyFromStorage}_{r,t,o,m} \ge 0 \qquad \forall\, r \in \mathcal{R},\ t \in \mathcal{T},\ m \in \mathcal{M},\ o \in \mathcal{O}
```

**`conversion_ls_is_binary`**

```math
\mathrm{Conversionls}_{i,s} = 0 \vee \mathrm{Conversionls}_{i,s} = 1 \qquad \forall\, i \in \mathcal{I},\ s \in \mathcal{S}
```

**`conversion_ld_is_binary`**

```math
\mathrm{Conversionld}_{i,d} = 0 \vee \mathrm{Conversionld}_{i,d} = 1 \qquad \forall\, i \in \mathcal{I},\ d \in \mathcal{D}
```

**`conversion_lh_is_binary`**

```math
\mathrm{Conversionlh}_{i,a} = 0 \vee \mathrm{Conversionlh}_{i,a} = 1 \qquad \forall\, i \in \mathcal{I},\ a \in \mathcal{A}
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

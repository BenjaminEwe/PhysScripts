# Units Reference

Every function argument that carries a unit accepts a Pint `Quantity`, a plain number, or a string such as `"2 m"` or `"9.81 m/s^2"` — see [Input Formats](index.md#input-formats). This page lists every unit in the registry with its symbol and all alternative names, grouped by subject, so you can find any spelling with Ctrl+F.

Keep in mind when typing units:

- Names are **case-sensitive** and multi-word names use **underscores**: `"2 degree_Celsius"`, `"2 nautical_mile"`. Single-word names take singular or plural: `"2 meter"`, `"2 meters"`.
- Compact glued symbols are accepted only when they have exactly one reading: `"2 m"` works, but `"2 ms"` is rejected (millisecond or meter·second). Spell prefixed units out in full — `"2 milliwatt"` works, while `"2 mW"` and `"2 MW"` are rejected as ambiguous.

```python
from physcripts import q

q("2 milliwatt")
# Quantity(2.0, "milliwatt")
q("2 kilowatt")
# Quantity(2.0, "kilowatt")
q("2 megahertz")
# Quantity(2.0, "megahertz")
q("2 microfarad")
# Quantity(2.0, "microfarad")
q("2 degree_Celsius")
# Quantity(2.0, "degree_Celsius")
q("2 celsius")
# Quantity(2.0, "degree_Celsius")
q("2 centigrade")
# Quantity(2.0, "centigrade")
q("2 nautical_mile")
# Quantity(2.0, "nautical_mile")
```

## Prefixes

Any prefix combines with any unit — `"2 milliwatt"`, `"2 kilowatt"`, `"2 megawatt"`, `"2 gigawatt"`, `"2 microwatt"`, `"2 nanowatt"`, `"2 milliampere"`, `"2 kilovolt"`, `"2 megahertz"`, `"2 gigahertz"`, `"2 microfarad"`, `"2 picometer"`, `"2 nanometer"`, `"2 kilobyte"`, `"2 megabyte"` all parse. The binary prefixes (`kibi`, `mebi`, ...) work the same way.

| Prefix | Symbol | Factor | Also known as |
| --- | --- | --- | --- |
| quecto | q | $10^{-30}$ | — |
| ronto | r | $10^{-27}$ | — |
| yocto | y | $10^{-24}$ | — |
| zepto | z | $10^{-21}$ | — |
| atto | a | $10^{-18}$ | — |
| femto | f | $10^{-15}$ | — |
| pico | p | $10^{-12}$ | — |
| nano | n | $10^{-9}$ | — |
| micro | μ | $10^{-6}$ | mc, mu, u, µ |
| milli | m | $10^{-3}$ | — |
| centi | c | $10^{-2}$ | — |
| deci | d | $10^{-1}$ | — |
| semi | semi | 0.5 | demi |
| sesqui | sesqui | 1.5 | — |
| deca | da | $10$ | deka |
| hecto | h | $10^{2}$ | — |
| kilo | k | $10^{3}$ | — |
| kibi | Ki | $1024$ | — |
| mega | M | $10^{6}$ | — |
| mebi | Mi | $1024^{2}$ | — |
| giga | G | $10^{9}$ | — |
| gibi | Gi | $1024^{3}$ | — |
| tera | T | $10^{12}$ | — |
| tebi | Ti | $1024^{4}$ | — |
| peta | P | $10^{15}$ | — |
| pebi | Pi | $1024^{5}$ | — |
| exa | E | $10^{18}$ | — |
| exbi | Ei | $1024^{6}$ | — |
| zetta | Z | $10^{21}$ | — |
| zebi | Zi | $1024^{7}$ | — |
| yotta | Y | $10^{24}$ | — |
| yobi | Yi | $1024^{8}$ | — |
| ronna | R | $10^{27}$ | — |
| quetta | Q | $10^{30}$ | — |

## Units by Subject

Each table lists every name the registry knows for a unit — its symbol, aliases and plural forms — so Ctrl+F finds any spelling. In input strings, use the exact `Unit` column spelling (case-sensitive, underscores between words); the alternative spellings are listed so you can recognise them.

### Space, Time and Geometry

| Unit | Symbol | Also known as |
| --- | --- | --- |
| acre | acre | acres |
| acre_foot | acre_foot | acre feet, acre foot, acre_feet, acre_feets, acre_foots |
| angstrom | Å | angstroms, Å, ångström |
| angstrom_star | Å_star | angstrom star, angstrom_stars, Å star |
| arcminute | arcmin | angular minute, angular_minute, angular_minutes, arc minute, arc_minute, arc_minutes, arcmins, arcminutes |
| arcsecond | arcsec | angular second, angular_second, angular_seconds, arc second, arc_second, arc_seconds, arcseconds, arcsecs |
| are | are | ares |
| astronomical_unit | au | astronomical unit, astronomical_units, aus |
| barrel | bbl | barrels, bbls |
| beer_barrel | beer_bbl | beer barrel, beer bbl, beer_barrels, beer_bbls |
| board_foot | FBM | BDFT, BDFTs, BF, BFs, board feet, board foot, board_feet, board_feets, board_foots, FBMs, super feet, super foot, super_feet, super_feets, super_foot, super_foots, superficial feet, superficial foot, superficial_feet, superficial_feets, superficial_foot, superficial_foots |
| bushel | bu | bus, bushels |
| cables_length | cables_length | cables length, cables_lengths |
| centimeter | cm | centimeters |
| century | century | centuries, centurys |
| chain | ch | chains, chs |
| common_year | common_year | common year, common_years |
| cubic_centimeter | cc | ccs, cubic centimeter, cubic_centimeters |
| cubic_foot | cu_ft | cu ft, cu_fts, cubic feet, cubic foot, cubic_feet, cubic_feets, cubic_foots |
| cubic_inch | cu_in | cu in, cu_ins, cubic inch, cubic inches, cubic_inchs |
| cubic_yard | cu_yd | cu yd, cu_yds, cubic yard, cubic yards, cubic_yards |
| cup | cp | cps, cups, liquid cup, liquid_cup, liquid_cups, US liquid cup, US_liquid_cup, US_liquid_cups |
| day | d | days |
| decimeter | dm | decimeters |
| degree | deg | angular degree, angular_degree, angular_degrees, arcdeg, arcdegree, arcdegrees, arcdegs, degrees, degs |
| dry_barrel | dry_barrel | dry barrel, dry_barrels, US dry barrel, US_dry_barrel, US_dry_barrels |
| dry_gallon | dgal | dgals, dry gallon, dry_gallons, US dry gallon, US_dry_gallon, US_dry_gallons |
| dry_pint | dpi | dpis, dry pint, dry_pints, US dry pint, US_dry_pint, US_dry_pints |
| dry_quart | dqt | dqts, dry quart, dry_quarts, US dry quart, US_dry_quart, US_dry_quarts |
| eon | eon | eons |
| fathom | fathom | fathoms |
| femtometer | fm | femtometers |
| fifth | fifth | fifths, US liquid fifth, US_liquid_fifth, US_liquid_fifths |
| fluid_dram | fldr | fldrs, fluid dram, fluid_drams, fluidram, fluidrams, US fluid dram, US liquid dram, US_fluid_dram, US_fluid_drams, US_liquid_dram, US_liquid_drams |
| fluid_ounce | floz | flozs, fluid ounce, fluid_ounces, US fluid ounce, US liquid ounce, US_fluid_ounce, US_fluid_ounces, US_liquid_ounce, US_liquid_ounces |
| foot | ft | feet, feets, foots, fts, international feet, international foot, international_feet, international_feets, international_foot, international_foots |
| fortnight | fortnight | fortnights |
| furlong | fur | furlongs, furs |
| gallon | gal | gallons, gals, liquid gallon, liquid_gallon, liquid_gallons, US liquid gallon, US_liquid_gallon, US_liquid_gallons |
| gill | gi | gills, gis, liquid gill, liquid_gill, liquid_gills, US liquid gill, US_liquid_gill, US_liquid_gills |
| grade | grad | gon, gons, grades, gradian, gradians, grads |
| gregorian_year | gregorian_year | gregorian year, gregorian_years |
| hand | hand | hands |
| hectare | ha | has, hectares |
| hogshead | hogshead | hogsheads |
| hour | h | hours, hr, hrs |
| imperial_barrel | imperial_bbl | imperial barrel, imperial bbl, imperial_barrels, imperial_bbls, UK bbl, UK_bbl, UK_bbls |
| imperial_bushel | imperial_bu | imperial bu, imperial bushel, imperial_bus, imperial_bushels, UK bushel, UK_bushel, UK_bushels |
| imperial_cup | imperial_cp | imperial cp, imperial cup, imperial_cps, imperial_cups, UK cup, UK_cup, UK_cups |
| imperial_fluid_drachm | imperial_fldr | imperial fldr, imperial fluid drachm, imperial fluid dram, imperial_fldrs, imperial_fluid_drachms, imperial_fluid_dram, imperial_fluid_drams |
| imperial_fluid_ounce | imperial_floz | imperial floz, imperial fluid ounce, imperial_flozs, imperial_fluid_ounces, UK fluid ounce, UK_fluid_ounce, UK_fluid_ounces |
| imperial_fluid_scruple | imperial_fluid_scruple | imperial fluid scruple, imperial_fluid_scruples |
| imperial_gallon | imperial_gal | imperial gal, imperial gallon, imperial_gallons, imperial_gals, UK gallon, UK_gallon, UK_gallons |
| imperial_gill | imperial_gi | imperial gi, imperial gill, imperial_gills, imperial_gis, UK gill, UK_gill, UK_gills |
| imperial_minim | imperial_minim | imperial minim, imperial_minims |
| imperial_peck | imperial_pk | imperial peck, imperial pk, imperial_pecks, imperial_pks, UK pk, UK_pk, UK_pks |
| imperial_pint | imperial_pt | imperial pint, imperial pt, imperial_pints, imperial_pts, UK pint, UK_pint, UK_pints |
| imperial_quart | imperial_qt | imperial qt, imperial quart, imperial_qts, imperial_quarts, UK quart, UK_quart, UK_quarts |
| inch | in | inches, inchs, ins, international inch, international inches, international_inch, international_inches, international_inchs |
| kilometer | km | kilometers |
| lambda | λ | lambdas |
| league | league | leagues |
| leap_year | leap_year | leap year, leap_years |
| light_year | ly | light year, light_years, lightyear, lightyears, lys |
| link | li | links, lis |
| liter | l | L, liters, litre, litres, ℓ |
| meter | m | meters, metre, metres |
| microliter | μl | microliters |
| micrometer | μm | micrometers |
| micron | μ | microns, µ |
| mil | mil | mils |
| mile | mi | international mile, international_mile, international_miles, miles, mis |
| millennium | millennium | millennia, millennias, millenniums |
| milliarcsecond | mas | milliarcseconds |
| minim | minim | minims |
| minute | min | mins, minutes |
| month | month | months |
| nautical_mile | nmi | nautical mile, nautical miles, nautical_miles, nmis |
| oil_barrel | oil_bbl | oil barrel, oil bbl, oil_barrels, oil_bbls |
| parsec | pc | parsecs, pcs |
| peck | pk | pecks, pks |
| pint | pt | liquid pint, liquid_pint, liquid_pints, pints, pts, US pint, US_pint, US_pints |
| quart | qt | liquid quart, liquid_quart, liquid_quarts, qts, quarts, US liquid quart, US_liquid_quart, US_liquid_quarts |
| radian | rad | radians, rads |
| rod | rd | perch, perchs, pole, poles, rds, rods |
| second | s | sec, seconds, secs |
| shot | jig | jigs, shots, US shot, US_shot, US_shots |
| sidereal_day | sidereal_day | sidereal day, sidereal_days |
| sidereal_month | sidereal_month | sidereal month, sidereal_months |
| sidereal_year | sidereal_year | sidereal year, sidereal_years |
| square_degree | sq_deg | sq deg, sq_degs, sqdeg, sqdegs, square degree, square_degrees |
| square_foot | sq_ft | sq ft, sq_fts, square feet, square foot, square_feet, square_feets, square_foots |
| square_inch | sq_in | sq in, sq_ins, square inch, square inches, square_inches, square_inchs |
| square_league | square_league | square league, square_leagues |
| square_mile | sq_mi | sq mi, sq_mis, square mile, square miles, square_miles |
| square_rod | sq_rd | sq perch, sq pole, sq rd, sq rod, sq_perch, sq_perchs, sq_pole, sq_poles, sq_rds, sq_rod, sq_rods, square rod, square_rods |
| square_survey_league | square_survey_league | square survey league, square_survey_leagues |
| square_survey_mile | square_survey_mile | square survey mile, square_survey_miles |
| square_survey_rod | sq_srd | sq srd, sq survey perch, sq survey pole, sq survey rod, sq_srds, sq_survey_perch, sq_survey_perchs, sq_survey_pole, sq_survey_poles, sq_survey_rod, sq_survey_rods, square survey rod, square_survey_rods |
| square_yard | sq_yd | sq yd, sq_yds, square yard, square yards, square_yards |
| steradian | sr | srs, steradians |
| stere | stere | steres |
| survey_acre | survey_acre | survey acre, survey_acres |
| survey_acre_foot | survey_acre_foot | survey acre feet, survey acre foot, survey_acre_feet, survey_acre_feets, survey_acre_foots |
| survey_cables_length | survey_cables_length | survey cables length, survey_cables_lengths |
| survey_chain | sch | schs, survey chain, survey_chains |
| survey_fathom | survey_fathom | survey fathom, survey_fathoms |
| survey_foot | sft | sfts, survey foot, survey_foots |
| survey_furlong | sfur | sfurs, survey furlong, survey_furlongs |
| survey_league | survey_league | survey league, survey_leagues |
| survey_link | sli | slis, survey link, survey_links |
| survey_mile | smi | smis, survey mile, survey_miles, us statute mile, us_statute_mile, us_statute_miles |
| survey_rod | srd | srds, survey perch, survey pole, survey rod, survey_perch, survey_perchs, survey_pole, survey_poles, survey_rods |
| synodic_month | synodic_month | lunar month, lunar_month, lunar_months, synodic month, synodic_months |
| tablespoon | tbsp | tablespoons, tbsps |
| tansec | tansec | tansecs |
| teaspoon | tsp | teaspoons, tsps |
| thou | th | mil length, mil_length, mil_lengths, thous, ths |
| tropical_month | tropical_month | tropical month, tropical_months |
| tropical_year | tropical_year | tropical year, tropical_years |
| turn | turn | circle, circles, cycle, cycles, revolution, revolutions, turns |
| week | week | weeks |
| yard | yd | international yard, international_yard, international_yards, yards, yds |
| year | a | julian year, julian_year, julian_years, years, yr, yrs |

### Mechanics

| Unit | Symbol | Also known as |
| --- | --- | --- |
| aberdeen | Ta | aberdeens, Tas |
| apothecary_dram | ap_dr | ap dr, ap_drs, apothecary drachm, apothecary dram, apothecary_drachm, apothecary_drachms, apothecary_drams, drachm, drachms |
| apothecary_ounce | ap_oz | ap oz, ap_ozs, apothecary ounce, apothecary_ounces |
| apothecary_pound | ap_lb | ap lb, ap_lbs, apothecary pound, apothecary_pounds |
| bag | bag | bags |
| bar | bar | bars |
| barye | Ba | barad, barads, barie, baries, barrie, barries, baryd, baryds, baryes, Bas |
| boiler_horsepower | boiler_horsepower | boiler horsepower, boiler_horsepowers |
| carat | ct | carats, cts |
| centipoise | cP | centipoises |
| conventional_mercury_density | ρHg | conventional mercury density, conventional_mercury_densitys |
| conventional_water_density | ρH2O | conventional water density, conventional_water_densitys |
| cooling_tower_ton | cooling_tower_ton | cooling tower ton, cooling_tower_tons |
| decitex | dTt | decitexs |
| denier | den | deniers, dens |
| dram | dr | avdp dram, avdp_dram, avdp_drams, avoirdupois dram, avoirdupois_dram, avoirdupois_drams, drams, drs |
| dtex | dtex | dtexs |
| dyne | dyn | dynes, dyns |
| erg | erg | ergs |
| foot_H2O | ftH2O | feet H2O, feet_H2O, feetH2O, foot H2O, ft H2O, ft_H2O |
| foot_H2O_4C | ftH2O_4C | feet H2O 4C, feet_H2O_4C, feetH2O 4C, feetH2O_4C, foot H2O 4C, ft H2O 4C, ft_H2O_4C, ftH2O 4C |
| foot_H2O_60F | ftH2O_60F | feet H2O 60F, feet_H2O_60F, feetH2O 60F, feetH2O_60F, foot H2O 60F, ft H2O 60F, ft_H2O_60F, ftH2O 60F |
| foot_Hg | ftHg | feet Hg, feet_Hg, feetHg, feetHgs, foot Hg, ft Hg, ft_Hg, ftHgs |
| foot_Hg_0C | ftHg_0C | feet Hg 0C, feet_Hg_0C, feetHg 0C, feetHg_0C, foot Hg 0C, ft Hg 0C, ft_Hg_0C, ftHg 0C |
| foot_Hg_32F | ftHg_32F | feet Hg 32F, feet_Hg_32F, feetHg 32F, feetHg_32F, foot Hg 32F, ft Hg 32F, ft_Hg_32F, ftHg 32F |
| foot_Hg_60F | ftHg_60F | feet Hg 60F, feet_Hg_60F, feetHg 60F, feetHg_60F, foot Hg 60F, ft Hg 60F, ft_Hg_60F, ftHg 60F |
| foot_per_second | fps | foot per second, foot_per_seconds |
| foot_pound | ft_lb | foot pound, foot_pounds, footpound, footpounds, ft lb, ft_lbs |
| force_gram | gf | force gram, force_grams, gfs, gram force, gram_force, gram_forces, pond, ponds |
| force_kilogram | kgf | force kilogram, force_kilograms, kgfs, kilogram force, kilogram_force, kilogram_forces |
| force_long_ton | force_long_ton | force long ton, force_long_tons, long ton force, long_ton_force, long_ton_forces |
| force_metric_ton | tf | force metric ton, force t, force_metric_tons, force_t, metric ton force, metric_ton_force, metric_ton_forces, t force, t_force, t_forces, tfs |
| force_ounce | ozf | force ounce, force_ounces, ounce force, ounce_force, ounce_forces, ozfs |
| force_pound | lbf | force pound, force_pounds, lbfs, pound force, pound_force, pound_forces |
| force_ton | force_ton | force short ton, force ton, force_short_ton, force_short_tons, force_tons, short ton force, short_ton_force, short_ton_forces, ton force, ton_force, ton_forces |
| galileo | Gal | galileos, Gals |
| grain | gr | grains, grs |
| gram | g | grams |
| horsepower | hp | horsepowers, hps, hydraulic horsepower, hydraulic_horsepower, hydraulic_horsepowers, UK horsepower, UK_horsepower, UK_horsepowers |
| hundredweight | cwt | cwts, hundredweights, short hundredweight, short_hundredweight, short_hundredweights |
| inch_H2O | inH2O | in H2O, in_H2O, inch H2O, inches H2O, inches_H2O, inchesH2O |
| inch_H2O_4C | inH2O_4C | in H2O 4C, in_H2O_4C, inch H2O 4C, inches H2O 4C, inches_H2O_4C, inchesH2O 4C, inchesH2O_4C, inH2O 4C |
| inch_H2O_60F | inH2O_60F | in H2O 60F, in_H2O_60F, inch H2O 60F, inches H2O 60F, inches_H2O_60F, inchesH2O 60F, inchesH2O_60F, inH2O 60F |
| inch_Hg | inHg | in Hg, in_Hg, inch Hg, inches Hg, inches_Hg, inchesHg, inchesHgs, inHgs |
| inch_Hg_0C | inHg_0C | in Hg 0C, in_Hg_0C, inch Hg 0C, inches Hg 0C, inches_Hg_0C, inchesHg 0C, inchesHg_0C, inHg 0C |
| inch_Hg_32F | inHg_32F | in Hg 32F, in_Hg_32F, inch Hg 32F, inches Hg 32F, inches_Hg_32F, inchesHg 32F, inchesHg_32F, inHg 32F |
| inch_Hg_60F | inHg_60F | in Hg 60F, in_Hg_60F, inch Hg 60F, inches Hg 60F, inches_Hg_60F, inchesHg 60F, inchesHg_60F, inHg 60F |
| joule | J | joules |
| jute | Tj | jutes, Tjs |
| kilogram | kg | kilograms |
| kilometer_per_hour | kph | kilometer per hour, kilometer_per_hours, KPH, KPHs, kphs |
| kilometer_per_second | kps | kilometer per second, kilometer_per_seconds |
| kip | kip | kips |
| kip_per_square_inch | ksi | kip per square inch, kip_per_square_inchs, ksis |
| knot | kn | international knot, international_knot, international_knots, knot international, knot_international, knot_internationals, knots, kns, kt, kts |
| LMH | LMH | LMHs |
| long_hundredweight | long_hundredweight | long hundredweight, long_hundredweights |
| long_ton | long_ton | long ton, long_tons |
| mercury_density_0C | ρHg_0C | mercury density 0C, ρHg 0C |
| mercury_density_32F | ρHg_32F | mercury density 32F, ρHg 32F |
| mercury_density_60F | ρHg_60F | mercury density 60F, ρHg 60F |
| meter_H2O | mH2O | m H2O, m_H2O, meter H2O |
| meter_H2O_4C | mH2O_4C | m H2O 4C, m_H2O_4C, meter H2O 4C, mH2O 4C |
| meter_H2O_60F | mH2O_60F | m H2O 60F, m_H2O_60F, meter H2O 60F, mH2O 60F |
| meter_Hg | mHg | m Hg, m_Hg, meter Hg, mHgs |
| meter_Hg_0C | mHg_0C | m Hg 0C, m_Hg_0C, meter Hg 0C, mHg 0C |
| meter_Hg_32F | mHg_32F | m Hg 32F, m_Hg_32F, meter Hg 32F, mHg 32F |
| meter_Hg_60F | mHg_60F | m Hg 60F, m_Hg_60F, meter Hg 60F, mHg 60F |
| meter_per_second | mps | meter per second, meter_per_seconds |
| meter_per_second_squared | meter_per_second_squared | meter per second squared, meter_per_second_squareds |
| metric_horsepower | metric_horsepower | metric horsepower, metric_horsepowers |
| metric_ton | t | metric ton, metric_tons, tonne, tonnes |
| microgram | μg | micrograms |
| mile_per_hour | mph | mile per hour, mile_per_hours, MPH, mphs, MPHs |
| milligram | mg | milligrams |
| newton | N | newtons |
| number_english | Ne | ECC, ECCs, NeC, NeCs, Nes, number english, number_englishs |
| number_meter | number_meter | number meter, number_meters |
| ounce | oz | avdp ounce, avdp_ounce, avdp_ounces, avoirdupois ounce, avoirdupois_ounce, avoirdupois_ounces, ounces, ozs |
| pascal | Pa | Pas, pascals |
| pennyweight | dwt | dwts, pennyweights |
| poise | P | poises |
| pound | lb | avdp pound, avdp_pound, avdp_pounds, avoirdupois pound, avoirdupois_pound, avoirdupois_pounds, lbs, pounds |
| pound_force_per_square_inch | psi | pound force per square inch, pound_force_per_square_inchs, psis |
| poundal | pdl | pdls, poundals |
| quarter | quarter | quarters |
| refrigeration_ton | refrigeration_ton | refrigeration ton, refrigeration_tons, ton of refrigeration, ton_of_refrigeration, ton_of_refrigerations |
| revolutions_per_minute | rpm | revolutions per minute, revolutions_per_minutes, rpms |
| revolutions_per_second | rps | revolutions per second, revolutions_per_seconds |
| reyn | reyn | reyns |
| rhe | rhe | rhes |
| RKM | RKM | RKMs |
| scruple | scruple | scruples |
| slinch | blob | blobs, slinchs, slugette, slugettes |
| slug | slug | slugs |
| standard_atmosphere | atm | atmosphere, atmospheres, atms, standard atmosphere, standard_atmospheres |
| stokes | St | Sts |
| stone | stone | stones |
| strain | ε | strains, ϵ |
| sverdrup | sv | sverdrups, svs |
| technical_atmosphere | at | ats, technical atmosphere, technical_atmospheres |
| tex | Tt | texs, Tts |
| ton | ton | short ton, short_ton, short_tons, tons |
| ton_TNT | tTNT | ton TNT, tTNTs |
| tonne_of_oil_equivalent | toe | toes, tonne of oil equivalent, tonne_of_oil_equivalents |
| torr | torr | torrs |
| troy_ounce | toz | ozt, ozts, tozs, troy ounce, troy_ounces |
| troy_pound | tlb | lbt, lbts, tlbs, troy pound, troy_pounds |
| UK_force_ton | UK_force_ton | UK force ton, UK ton force, UK_force_tons, UK_ton_force, UK_ton_forces |
| UK_hundredweight | UK_cwt | UK cwt, UK hundredweight, UK_cwts, UK_hundredweights |
| UK_ton | UK_ton | UK ton, UK tons, UK_tons |
| US_force_ton | US_force_ton | US force ton, US ton force, US_force_tons, US_ton_force, US_ton_forces |
| US_hundredweight | US_cwt | US cwt, US hundredweight, US_cwts, US_hundredweights |
| US_ton | US_ton | US ton, US tons, US_tons |
| water_density_4C | ρH2O_4C | water density 4C, ρH2O 4C |
| water_density_60F | ρH2O_60F | water density 60F, ρH2O 60F |
| watt | W | watts |
| watt_hour | Wh | kilowatt hours, watt hour, watt hours, watt_hours, watthour, watthours, Whs |

### Thermodynamics and Heat

| Unit | Symbol | Also known as |
| --- | --- | --- |
| atmosphere_liter | atm_l | atm l, atmosphere liter, atmosphere_liters |
| british_thermal_unit | Btu | british thermal unit, British thermal units, british_thermal_units, BTU, Btu iso, Btu_iso, Btu_isos, BTUs, Btus |
| calorie | cal | cal th, cal_th, cal_ths, calories, cals, thermochemical calorie, thermochemical_calorie, thermochemical_calories |
| clausius | Cl | Cls |
| degree_Celsius | °C | celsius, degC, degCs, degree Celsius, degreeC, degreeCs, degrees Celsius |
| degree_Fahrenheit | °F | degF, degFs, degree Fahrenheit, degreeF, degreeFs, degrees Fahrenheit, fahrenheit, fahrenheits |
| degree_Rankine | °R | degR, degree Rankine, degreeR, degreeRs, degrees Rankine, degRs, rankine, rankines |
| degree_Reaumur | °Re | degRe, degree Reaumur, degree Réaumur, degree_Réaumur, degreeRe, degreeRes, degrees Reaumur, degRes, reaumur, reaumurs, réaumur |
| delta_degree_Celsius | Δ°C | delta celsius, delta degC, delta degree Celsius, delta degreeC, delta_celsius, delta_degC, delta_degreeC, Δcelsius, ΔdegC, ΔdegreeC |
| delta_degree_Fahrenheit | Δ°F | delta degF, delta degree Fahrenheit, delta degreeF, delta fahrenheit, delta_degF, delta_degreeF, delta_fahrenheit, delta_fahrenheits, ΔdegF, ΔdegreeF, Δfahrenheit |
| delta_degree_Reaumur | Δ°Re | delta degRe, delta degree Reaumur, delta degree Réaumur, delta degreeRe, delta reaumur, delta réaumur, delta_degRe, delta_degree_Réaumur, delta_degreeRe, delta_reaumur, delta_reaumurs, delta_réaumur, ΔdegRe, Δdegree Réaumur, Δdegree_Réaumur, ΔdegreeRe, Δreaumur, Δréaumur |
| entropy_unit | eu | entropy unit, entropy_units, eus |
| fifteen_degree_calorie | cal_15 | cal 15, fifteen degree calorie, fifteen_degree_calories |
| international_british_thermal_unit | Btu_it | Btu it, Btu_its, international british thermal unit, international_british_thermal_units |
| international_calorie | cal_it | cal it, cal_its, international calorie, international steam table calorie, international_calories, international_steam_table_calorie, international_steam_table_calories |
| kelvin | K | degK, degKs, degree Kelvin, degree_Kelvin, degreeK, degreeKs, kelvins, °K |
| quadrillion_Btu | quad | quadrillion Btu, quads |
| therm | thm | EC therm, EC_therm, EC_therms, therms, thms |
| thermochemical_british_thermal_unit | Btu_th | Btu th, Btu_ths, thermochemical british thermal unit, thermochemical_british_thermal_units |
| US_therm | US_therm | US therm, US_therms |

### Electromagnetism

| Unit | Symbol | Also known as |
| --- | --- | --- |
| abampere | abA | abamperes, abAs |
| abcoulomb | abC | abcoulombs, abCs |
| abfarad | abF | abfarads, abFs |
| abhenry | abH | abhenrys, abHs |
| abohm | abΩ | abohms |
| absiemens | abS | abmho, abmhos, abSs |
| abvolt | abV | abvolts, abVs |
| ampere | A | amp, amperes, amps |
| ampere_hour | Ah | Ahs, ampere hour, ampere_hours |
| ampere_turn | At | ampere turn, ampere_turns, Ats |
| biot | Bi | biots, Bis |
| biot_turn | biot_turn | biot turn, biot_turns |
| buckingham | buckingham | buckinghams |
| circular_mil | cmil | circular mil, circular_mils, cmils |
| conventional_ampere_90 | A_90 | A 90, conventional ampere 90 |
| conventional_coulomb_90 | C_90 | C 90, conventional coulomb 90 |
| conventional_farad_90 | F_90 | conventional farad 90, F 90 |
| conventional_henry_90 | H_90 | conventional henry 90, H 90 |
| conventional_ohm_90 | Ω_90 | conventional ohm 90, ohm 90, ohm_90, Ω 90 |
| conventional_volt_90 | V_90 | conventional volt 90, V 90 |
| conventional_watt_90 | W_90 | conventional watt 90, W 90 |
| coulomb | C | coulombs |
| debye | D | debyes |
| electrical_horsepower | electrical_horsepower | electrical horsepower, electrical_horsepowers |
| farad | F | farads |
| franklin | Fr | esu, esus, franklins, Frs, statC, statcoulomb, statcoulombs, statCs |
| gamma | γ | gammas |
| gauss | G | — |
| gilbert | Gb | Gbs, gilberts |
| henry | H | henrys |
| maxwell | Mx | maxwells, Mxs |
| mean_international_ampere | A_it | A it, A_its, mean international ampere, mean_international_amperes |
| mean_international_ohm | Ω_it | mean international ohm, mean_international_ohms, ohm it, ohm_it, ohm_its, Ω it |
| mean_international_volt | V_it | mean international volt, mean_international_volts, V it, V_its |
| oersted | Oe | oersteds, Oes, ørsted |
| ohm | Ω | ohms |
| siemens | S | mho, mhos |
| statampere | statA | statamperes, statAs |
| statfarad | statF | statfarads, statFs |
| stathenry | statH | stathenrys, statHs |
| statmho | statmho | statmhos |
| statohm | statΩ | statohms |
| stattesla | statT | statteslas, statTs |
| statvolt | statV | statvolts, statVs |
| statweber | statWb | statWbs, statwebers |
| tesla | T | teslas |
| townsend | Td | Tds, townsends |
| unit_pole | unit_pole | unit pole, unit_poles |
| US_international_ampere | A_US | A US, US international ampere, US_international_amperes |
| US_international_ohm | Ω_US | ohm US, ohm_US, US international ohm, US_international_ohms, Ω US |
| US_international_volt | V_US | US international volt, US_international_volts, V US |
| volt | V | volts |
| volt_ampere | VA | VAs, volt ampere, volt_amperes |
| weber | Wb | Wbs, webers |

### Waves, Optics and Radiation

| Unit | Symbol | Also known as |
| --- | --- | --- |
| absorbance_unit | AU | absorbance unit, absorbance_units, AUs |
| beats_per_minute | bpm | beats per minute, beats_per_minutes, bpms |
| becquerel | Bq | becquerels, Bqs |
| candela | cd | candelas, candle, candles, cds |
| curie | Ci | Cis, curies |
| decibel | dB | dBs, decibels |
| decibelmicrowatt | dBu | dBus, decibelmicrowatts |
| decibelmilliwatt | dBm | dBms, decibelmilliwatts |
| decibelwatt | dBW | dBWs, decibelwatts |
| gray | Gy | grays, Gys |
| hertz | Hz | hertzs, Hzs |
| lambert | lambert | lamberts |
| langley | Ly | langleys, Lys |
| lumen | lm | lms, lumens |
| lux | lx | luxs, lxs |
| neper | Np | nepers, Nps |
| nit | nit | nits |
| octave | oct | octaves, octs |
| peak_sun_hour | PSH | peak sun hour, peak_sun_hours, PSHs |
| rads | rads | — |
| refractive_index_unit | RIU | refractive index unit, refractive_index_units, RIUs |
| rem | rem | rems |
| roentgen | roentgen | roentgens, röntgen |
| rutherford | Rd | Rds, rutherfords |
| sievert | Sv | sieverts, Svs |
| sound_pressure_level | SPL | sound pressure level, sound_pressure_levels, SPLs |
| stilb | stilb | stilbs |

### Atomic, Nuclear and Fundamental Physics

| Unit | Symbol | Also known as |
| --- | --- | --- |
| atomic_unit_of_current | a_u_current | a u current, a_u_currents, atomic unit of current, atomic_unit_of_currents |
| atomic_unit_of_electric_field | a_u_electric_field | a u electric field, a_u_electric_fields, atomic unit of electric field, atomic_unit_of_electric_fields |
| atomic_unit_of_electric_field_gradient | a_u_efg | a u efg, a_u_efgs, atomic unit of electric field gradient, atomic_unit_of_electric_field_gradients |
| atomic_unit_of_force | a_u_force | a u force, a_u_forces, atomic unit of force, atomic_unit_of_forces |
| atomic_unit_of_intensity | a_u_intensity | a u intensity, a_u_intensitys, atomic unit of intensity, atomic_unit_of_intensitys |
| atomic_unit_of_temperature | a_u_temp | a u temp, a_u_temps, atomic unit of temperature, atomic_unit_of_temperatures |
| atomic_unit_of_time | a_u_time | a u time, a_u_times, atomic unit of time, atomic_unit_of_times |
| barn | b | barns |
| bohr | a_0 | a 0, a u length, a0, a_u_length, a_u_lengths, atomic unit of length, atomic_unit_of_length, atomic_unit_of_lengths, bohr radius, bohr_radius, bohrs |
| dalton | Da | daltons, Das |
| electron_volt | eV | electron volt, electron_volts, electronvolt, electronvolts, eVs |
| fermi | fm | fermis, fms |
| hartree | E_h | a u energy, a_u_energy, a_u_energys, atomic unit of energy, atomic_unit_of_energy, atomic_unit_of_energys, E h, Eh, Ehs, hartree energy, hartree_energy, hartree_energys, hartrees |
| planck_current | planck_current | planck current, planck_currents |
| planck_length | planck_length | planck length, planck_lengths |
| planck_mass | planck_mass | planck mass |
| planck_temperature | planck_temperature | planck temperature, planck_temperatures |
| planck_time | planck_time | planck time, planck_times |
| rydberg | Ry | rydbergs, Rys |
| shake | shake | shakes |
| unified_atomic_mass_unit | u | amu, amus, unified atomic mass unit, unified_atomic_mass_units |
| x_unit_Cu | Xu_Cu | x unit Cu, Xu Cu |
| x_unit_Mo | Xu_Mo | x unit Mo, Xu Mo |

### Chemistry and Amount of Substance

| Unit | Symbol | Also known as |
| --- | --- | --- |
| darcy | darcy | darcys |
| enzyme_unit | U | enzyme unit, enzyme_units, enzymeunit, enzymeunits |
| faraday | faraday | faradays |
| katal | kat | katals, kats |
| micromole | μmol | micromoles |
| molar | M | molars |
| mole | mol | moles, mols |
| particle | particle | molec, molecs, molecule, molecules, particles |
| reciprocal_centimeter | cm_1 | cm 1, kayser, kaysers, reciprocal centimeter, reciprocal_centimeters |
| standard_liter_per_minute | slpm | slm, slms, slpms, standard liter per minute, standard_liter_per_minutes |
| svedberg | svedberg | svedbergs |

### Computing, Data and Imaging

| Unit | Symbol | Also known as |
| --- | --- | --- |
| baud | Bd | bauds, Bds, bps |
| bit | bit | bits |
| bits_per_pixel | bpp | bits per pixel, bits_per_pixels, bpps |
| byte | B | bytes, octet, octets |
| cicero | cicero | ciceros |
| count | count | counts |
| counts_per_second | cps | counts per second, counts_per_seconds |
| css_pixel | px | css pixel, css_pixels, pxs |
| didot | didot | didots |
| percent | % | percents |
| permille | ‰ | permilles |
| pica | pica | picas, printers pica, printers_pica, printers_picas |
| pixel | pixel | dot, dots, pel, pels, picture element, picture_element, picture_elements, pixels |
| pixels_per_centimeter | PPCM | pixels per centimeter, pixels_per_centimeters, PPCMs |
| pixels_per_inch | dots_per_inch | dots per inch, dots_per_inchs, DPI, DPIs, pixels per inch, pixels_per_inchs, PPI, ppi, PPIs, ppis, printers dpi, printers_dpi, printers_dpis |
| point | pp | big point, big_point, big_points, bp, bps, points, pps, printers point, printers_point, printers_points |
| ppm | ppm | ppms |
| scaled_point | scaled_point | scaled point, scaled_points |
| tex_cicero | tex_cicero | tex cicero, tex_ciceros |
| tex_didot | tex_didot | tex didot, tex_didots |
| tex_pica | tex_pica | tex pica, tex_picas |
| tex_point | tex_point | tex point, tex_points |

### Constants and Mathematical Quantities Defined as Units

Pint defines these physical and mathematical constants as units, so strings like `"2 boltzmann_constant"` parse. They are constants, not units you would normally attach to a measurement.

| Unit | Symbol | Also known as |
| --- | --- | --- |
| atomic_mass_constant | m_u | atomic mass constant, atomic_mass_constants, m u |
| avogadro_constant | N_A | avogadro constant, avogadro_constants, N A |
| avogadro_number | avogadro_number | avogadro number, avogadro_numbers |
| bohr_magneton | µ_B | bohr magneton, bohr_magnetons, mu B, mu_B, µ B |
| boltzmann_constant | k | boltzmann constant, boltzmann_constants, k B, k_B |
| classical_electron_radius | r_e | classical electron radius, r e |
| conductance_quantum | G_0 | conductance quantum, conductance_quantums, G 0 |
| conventional_josephson_constant | K_J90 | conventional josephson constant, conventional_josephson_constants, K J90 |
| conventional_von_klitzing_constant | R_K90 | conventional von klitzing constant, conventional_von_klitzing_constants, R K90 |
| coulomb_constant | k_C | coulomb constant, coulomb_constants, k C |
| decade | decade | decades |
| dirac_constant | ħ | a u action, a_u_action, a_u_actions, atomic unit of action, atomic_unit_of_action, atomic_unit_of_actions, dirac constant, dirac_constants, hbar, hbars |
| electron_g_factor | g_e | electron g factor, electron_g_factors, g e |
| electron_mass | m_e | a u mass, a_u_mass, atomic unit of mass, atomic_unit_of_mass, electron mass, m e |
| elementary_charge | e | elementary charge, elementary_charges |
| eulers_number | eulers_number | eulers number, eulers_numbers |
| faraday_constant | faraday_constant | faraday constant, faraday_constants |
| fine_structure_constant | α | alpha, alphas, fine structure constant, fine_structure_constants |
| first_radiation_constant | c_1 | c 1, first radiation constant, first_radiation_constants |
| gamma_mass | gamma_mass | gamma mass |
| impedance_of_free_space | Z_0 | characteristic impedance of vacuum, characteristic_impedance_of_vacuum, characteristic_impedance_of_vacuums, impedance of free space, impedance_of_free_spaces, Z 0 |
| josephson_constant | K_J | josephson constant, josephson_constants, K J |
| ln10 | ln10 | — |
| magnetic_flux_quantum | Φ_0 | magnetic flux quantum, magnetic_flux_quantums, Phi 0, Phi_0, Φ 0 |
| molar_gas_constant | R | molar gas constant, molar_gas_constants |
| neutron_mass | m_n | m n, neutron mass |
| newtonian_constant_of_gravitation | newtonian_constant_of_gravitation | gravitational constant, gravitational_constant, gravitational_constants, newtonian constant of gravitation, newtonian_constant_of_gravitations |
| nuclear_magneton | µ_N | mu N, mu_N, nuclear magneton, nuclear_magnetons, µ N |
| pi | π | pis |
| planck_constant | ℎ | planck constant, planck_constants |
| proton_mass | m_p | m p, proton mass |
| rydberg_constant | R_∞ | R inf, R ∞, R_inf, R_infs, rydberg constant, rydberg_constants |
| second_radiation_constant | c_2 | c 2, second radiation constant, second_radiation_constants |
| speed_of_light | c | c 0, c_0, speed of light, speed_of_lights |
| standard_gravity | g_0 | g 0, g n, g0, g_n, gravity, gravitys, standard gravity, standard_gravitys |
| stefan_boltzmann_constant | σ | sigma, sigmas, stefan boltzmann constant, stefan_boltzmann_constants |
| thomson_cross_section | σ_e | sigma e, sigma_e, thomson cross section, thomson_cross_sections, σ e |
| vacuum_permeability | µ_0 | magnetic constant, magnetic_constant, magnetic_constants, mu 0, mu0, mu_0, vacuum permeability, vacuum_permeabilitys, µ 0 |
| vacuum_permittivity | ε_0 | electric constant, electric_constant, electric_constants, eps 0, eps0, eps_0, epsilon 0, epsilon_0, vacuum permittivity, vacuum_permittivitys, ε 0 |
| von_klitzing_constant | R_K | R K, von klitzing constant, von_klitzing_constants |
| wien_frequency_displacement_law_constant | wien_frequency_displacement_law_constant | wien frequency displacement law constant, wien_frequency_displacement_law_constants |
| wien_u | wien_u | wien u |
| wien_wavelength_displacement_law_constant | wien_wavelength_displacement_law_constant | wien wavelength displacement law constant, wien_wavelength_displacement_law_constants |
| wien_x | wien_x | wien x |
| zeta | ζ | zetas |

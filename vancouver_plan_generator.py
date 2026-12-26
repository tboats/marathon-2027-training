"""
vancouver_plan_generator.py - Comprehensive 31-week periodized training plan
and daily workout details for the BMO Vancouver Marathon 2027 (May 2, 2027).
Target: 3:15:00 (7:26 min/mile / 4:37 min/km)
"""

import os
import sys

from plan_details_generator import apply_lifting_schedule

def get_vancouver_phases():
    return [
        {
            'phase_num': 1,
            'name': 'Aerobic Foundation & Hill Durability',
            'weeks': 'Weeks 1-6',
            'date_range': '2026-09-28 to 2026-11-08',
            'focus': 'Establish consistent aerobic volume (32–40 mpw). Build quad resilience on Seattle rolling terrain to prepare for Vancouver\'s Camosun Hill (Mile 6). Conclude with Benchmark 1 (5k Time Trial).',
            'target_mileage_range': '32 - 40 mpw'
        },
        {
            'phase_num': 2,
            'name': 'Aerobic Base Expansion & Turnover',
            'weeks': 'Weeks 7-12',
            'date_range': '2026-11-09 to 2026-12-20',
            'focus': 'Expand volume safely to 48 mpw. Integrate weekly strides and steady progressive long runs (14–16 mi). Build robust mitochondrial density and lipid oxidation capacity.',
            'target_mileage_range': '42 - 48 mpw'
        },
        {
            'phase_num': 3,
            'name': 'Lactate Threshold & Cruise Intervals',
            'weeks': 'Weeks 13-18',
            'date_range': '2026-12-21 to 2027-01-31',
            'focus': 'Push threshold pace from 7:40 down toward 7:05/mi via 1-mile cruise intervals and tempo runs. Benchmark 2: 10k Tune-Up Race in Week 16 (< 43:00).',
            'target_mileage_range': '42 - 52 mpw'
        },
        {
            'phase_num': 4,
            'name': 'Marathon-Specific MP & Half Marathon Test',
            'weeks': 'Weeks 19-24',
            'date_range': '2027-02-01 to 2027-03-14',
            'focus': 'Embed sustained 6–8 mile blocks at Goal Marathon Pace (7:26/mi). Benchmark 3: Half Marathon Tune-Up Race in Week 22 (sub-1:33:30 target).',
            'target_mileage_range': '48 - 54 mpw'
        },
        {
            'phase_num': 5,
            'name': 'Peak Volume & Vancouver Course Simulation',
            'weeks': 'Weeks 25-28',
            'date_range': '2027-03-15 to 2027-04-11',
            'focus': 'Peak mileage (54–58 mpw). 19–21 mile long runs simulating Camosun climb (early surge), Marine Drive descent (quad control), and flat Seawall metronome pacing.',
            'target_mileage_range': '52 - 58 mpw'
        },
        {
            'phase_num': 6,
            'name': 'Sharpening, 3-Week Taper & Vancouver Race',
            'weeks': 'Weeks 29-31',
            'date_range': '2027-04-12 to 2027-05-02',
            'focus': 'Systematic taper (75% -> 55% -> 35% volume). Full glycogen restoration, fresh legs, and race execution on Sunday, May 2, 2027 for a sub-3:15 finish.',
            'target_mileage_range': '40 -> 28 -> 18 mpw + 26.2'
        }
    ]

def get_vancouver_weekly_plan():
    """
    Returns the complete 31-week plan for Vancouver Marathon 2027.
    Every week's daily running miles mathematically sum to target_miles.
    """
    raw_weeks = [
        # Phase 1: Weeks 1-6 (Foundation & Hills)
        {
            'week': 1, 'phase': 1, 'dates': 'Sep 28 - Oct 04', 'target_miles': 32,
            'long_run': '9 miles easy aerobic (8:50-9:20/mi)',
            'midweek_key': '6 miles including 6 x 100m uphill strides',
            'structure': 'Mon: Rest | Tue: 6mi (easy + strides) | Wed: 7mi (aerobic base) | Thu: 5mi (easy) | Fri: Rest | Sat: 9mi (Long Run) | Sun: 5mi (recovery)',
            'breakdown': '6 + 7 + 5 + 9 + 5 = 32 mi',
            'proxy_checkpoint': 'Establish clean Zone 2 baseline HR (< 140 bpm).'
        },
        {
            'week': 2, 'phase': 1, 'dates': 'Oct 05 - Oct 11', 'target_miles': 34,
            'long_run': '10 miles rolling hills steady (8:45-9:15/mi)',
            'midweek_key': '6 miles aerobic + 6 x 100m flat strides (>178 spm)',
            'structure': 'Mon: Rest | Tue: 6mi (aerobic + strides) | Wed: 8mi (steady aerobic) | Thu: 5mi (easy) | Fri: Rest | Sat: 10mi (Long Run) | Sun: 5mi (recovery)',
            'breakdown': '6 + 8 + 5 + 10 + 5 = 34 mi',
            'proxy_checkpoint': 'Cadence check: steady 178+ spm on easy miles.'
        },
        {
            'week': 3, 'phase': 1, 'dates': 'Oct 12 - Oct 18', 'target_miles': 36,
            'long_run': '11 miles progression (finish last 2mi @ 8:20/mi)',
            'midweek_key': '7 miles including 6 x 60-second hill surges (4-6% grade)',
            'structure': 'Mon: Rest | Tue: 7mi (hill surges) | Wed: 8mi (aerobic base) | Thu: 5mi (easy) | Fri: Rest | Sat: 11mi (Long Run) | Sun: 5mi (recovery)',
            'breakdown': '7 + 8 + 5 + 11 + 5 = 36 mi',
            'proxy_checkpoint': 'Aerobic Efficiency Factor (EF) on 8mi run.'
        },
        {
            'week': 4, 'phase': 1, 'dates': 'Oct 19 - Oct 25', 'target_miles': 38,
            'long_run': '12 miles easy conversational (8:45-9:05/mi)',
            'midweek_key': '7 miles with 20 min steady state @ 7:45/mi (AeT)',
            'structure': 'Mon: Rest | Tue: 7mi (steady tempo) | Wed: 9mi (aerobic base) | Thu: 5mi (easy) | Fri: Rest | Sat: 12mi (Long Run) | Sun: 5mi (recovery)',
            'breakdown': '7 + 9 + 5 + 12 + 5 = 38 mi',
            'proxy_checkpoint': 'First Aerobic Decoupling test on 12-miler (< 6%).'
        },
        {
            'week': 5, 'phase': 1, 'dates': 'Oct 26 - Nov 01', 'target_miles': 32,
            'long_run': '10 miles easy (Down-week / Adaptation)',
            'midweek_key': '7 miles aerobic + 6 x 100m snappy strides',
            'structure': 'Mon: Rest | Tue: 5mi (easy + strides) | Wed: 7mi (aerobic) | Thu: 5mi (easy) | Fri: Rest | Sat: 10mi (Long Run) | Sun: 5mi (recovery)',
            'breakdown': '5 + 7 + 5 + 10 + 5 = 32 mi',
            'proxy_checkpoint': 'Resting HR and musculoskeletal recovery check.'
        },
        {
            'week': 6, 'phase': 1, 'dates': 'Nov 02 - Nov 08', 'target_miles': 40,
            'long_run': '13 miles easy-steady rolling hills',
            'midweek_key': '8 miles total: 5k Time Trial (2mi warm + 3.1mi TT + 2.9mi cool)',
            'structure': 'Mon: Rest | Tue: 8mi (5k Time Trial session) | Wed: 9mi (aerobic base) | Thu: 5mi (easy) | Fri: Rest | Sat: 13mi (Long Run) | Sun: 5mi (recovery)',
            'breakdown': '8 + 9 + 5 + 13 + 5 = 40 mi',
            'proxy_checkpoint': 'Benchmark 1: 5k Time Trial (Target: sub-21:30, VDOT 47.5).'
        },

        # Phase 2: Weeks 7-12 (Aerobic Base Expansion)
        {
            'week': 7, 'phase': 2, 'dates': 'Nov 09 - Nov 15', 'target_miles': 42,
            'long_run': '14 miles steady with rolling elevation (🥣 PRE-RUN CARBS: eat toast/banana + espresso 60m before; in-run gel @ 45m & 90m)',
            'midweek_key': '8 miles total: Cruise Intervals 4 x 1 mile @ 7:15/mi (60s rest)',
            'structure': 'Mon: Rest | Tue: 8mi (cruise intervals) | Wed: 9mi (aerobic base) | Thu: 6mi (easy) | Fri: Rest | Sat: 14mi (Long Run) | Sun: 5mi (recovery)',
            'breakdown': '8 + 9 + 6 + 14 + 5 = 42 mi',
            'proxy_checkpoint': 'HR recovery rate between 1-mile cruise intervals. 🥣 FUELING MILESTONE: Begin pre-run carb fueling on Saturday long runs (14+ mi) to train gut and spare muscle.'
        },
        {
            'week': 8, 'phase': 2, 'dates': 'Nov 16 - Nov 22', 'target_miles': 35,
            'long_run': '14–15 miles aerobic in Maui (sunrise, strict HR < 146 bpm)',
            'midweek_key': '8 miles total: 25 min continuous Tempo @ 7:15/mi (Tue in Seattle before flight)',
            'structure': 'Mon: Rest | Tue: 8mi (tempo run) | Wed: Rest (Travel to Maui) | Thu: Rest (Maui) | Fri: 8mi (aerobic base) | Sat: 14mi (Long Run) | Sun: 5mi (recovery)',
            'breakdown': '8 + 8 + 14 + 5 = 35 mi (Maui travel adjustment)',
            'proxy_checkpoint': 'Heat & humidity HR discipline in Maui (target < 146 bpm on Long Run).'
        },
        {
            'week': 9, 'phase': 2, 'dates': 'Nov 23 - Nov 29', 'target_miles': 40,
            'long_run': '14 miles easy aerobic (Thanksgiving consolidation in Seattle)',
            'midweek_key': '8 miles aerobic + 8 x 100m flat strides (Tue in Maui)',
            'structure': 'Mon: Rest | Tue: 8mi (aerobic + strides) | Wed: 7mi (steady aerobic) | Thu: 6mi (easy) | Fri: Rest | Sat: 14mi (Long Run) | Sun: 5mi (recovery)',
            'breakdown': '8 + 7 + 6 + 14 + 5 = 40 mi (Maui return)',
            'proxy_checkpoint': 'Post-travel recovery readiness and smooth return to Seattle hills.'
        },
        {
            'week': 10, 'phase': 2, 'dates': 'Nov 30 - Dec 06', 'target_miles': 46,
            'long_run': '16 miles easy-steady with gel practice at min 45',
            'midweek_key': '9 miles total: Cruise Intervals 5 x 1 mile @ 7:10/mi (60s rest)',
            'structure': 'Mon: Rest | Tue: 9mi (cruise intervals) | Wed: 10mi (aerobic base) | Thu: 6mi (easy) | Fri: Rest | Sat: 16mi (Long Run) | Sun: 5mi (recovery)',
            'breakdown': '9 + 10 + 6 + 16 + 5 = 46 mi',
            'proxy_checkpoint': 'Target: verify raw aerobic EF exceeds 1.34.'
        },
        {
            'week': 11, 'phase': 2, 'dates': 'Dec 07 - Dec 13', 'target_miles': 48,
            'long_run': '16 miles with 4 miles continuous @ Goal MP (7:26/mi)',
            'midweek_key': '9 miles total: 30 min continuous Tempo @ 7:08-7:12/mi',
            'structure': 'Mon: Rest | Tue: 9mi (threshold tempo) | Wed: 11mi (aerobic base) | Thu: 6mi (easy) | Fri: Rest | Sat: 16mi (Long Run w/ 4mi MP) | Sun: 6mi (recovery)',
            'breakdown': '9 + 11 + 6 + 16 + 6 = 48 mi',
            'proxy_checkpoint': 'Check HR during 4 miles @ 7:26 (Target < 160 bpm).'
        },
        {
            'week': 12, 'phase': 2, 'dates': 'Dec 14 - Dec 20', 'target_miles': 44,
            'long_run': '15 miles easy (Pre-Holiday consolidation)',
            'midweek_key': '8 miles aerobic + 6 x 20s (~100m) strides @ 5:30–5:50/mi (walk-back 45–60s to <125 bpm)',
            'structure': 'Mon: Rest | Tue: 8mi (easy + strides) | Wed: 9mi (aerobic base) | Thu: 7mi (easy) | Fri: Rest | Sat: 15mi (Long Run) | Sun: 5mi (recovery)',
            'breakdown': '8 + 9 + 7 + 15 + 5 = 44 mi',
            'proxy_checkpoint': 'Adaptation review: baseline readiness ahead of winter block.'
        },

        # Phase 3: Weeks 13-18 (Lactate Threshold & Speed-Endurance)
        {
            'week': 13, 'phase': 3, 'dates': 'Dec 21 - Dec 27', 'target_miles': 42,
            'long_run': '14 miles easy aerobic (Holiday week)',
            'midweek_key': '8 miles total: 3 x 1.5 miles @ 7:10/mi (90s rest)',
            'structure': 'Mon: Rest | Tue: 8mi (tempo intervals) | Wed: Rest (Upper Body) | Thu: 9mi (aerobic base) | Fri: 6mi (easy) | Sat: 14mi (Long Run) | Sun: 5mi (recovery)',
            'breakdown': '8 + 9 + 6 + 14 + 5 = 42 mi',
            'proxy_checkpoint': 'Consolidation check: maintaining rhythm through holidays.'
        },
        {
            'week': 14, 'phase': 3, 'dates': 'Dec 28 - Jan 03', 'target_miles': 46,
            'long_run': '16 miles steady aerobic (8:35-8:50/mi)',
            'midweek_key': '9 miles total: 6 x 1 mile @ 7:05/mi (75s jog recovery)',
            'structure': 'Mon: Rest | Tue: 9mi (6x1mi T-intervals) | Wed: 10mi (aerobic) | Thu: 6mi (easy) | Fri: Rest | Sat: 16mi (Long Run) | Sun: 5mi (recovery)',
            'breakdown': '9 + 10 + 6 + 16 + 5 = 46 mi',
            'proxy_checkpoint': 'T-Pace stability: holding 7:05 pace under 163 bpm.'
        },
        {
            'week': 15, 'phase': 3, 'dates': 'Jan 04 - Jan 10', 'target_miles': 48,
            'long_run': '17 miles with 5 miles @ Goal MP (7:26/mi)',
            'midweek_key': '9 miles total: 2 x 2 miles @ 7:00/mi (2 min rest)',
            'structure': 'Mon: Rest | Tue: 9mi (2x2mi tempo) | Wed: 10mi (aerobic base) | Thu: 7mi (easy) | Fri: Rest | Sat: 17mi (Long Run w/ 5mi MP) | Sun: 5mi (recovery)',
            'breakdown': '9 + 10 + 7 + 17 + 5 = 48 mi',
            'proxy_checkpoint': 'Decoupling test on 17-miler (Target < 5.0%).'
        },
        {
            'week': 16, 'phase': 3, 'dates': 'Jan 11 - Jan 17', 'target_miles': 40,
            'long_run': '11 miles total: 10k Tune-Up Race (2.5mi warm + 6.2mi race + 2.3mi easy cool)',
            'midweek_key': '6 miles easy + 4 x 20s (~100m) strides @ 5:30–5:50/mi (walk-back 45–60s to <125 bpm)',
            'structure': 'Mon: Rest | Tue: 6mi (easy + strides) | Wed: 9mi (aerobic) | Thu: 6mi (easy) | Fri: Rest | Sat: 8mi (easy) | Sun: 11mi (10k Tune-up Race Day)',
            'breakdown': '6 + 9 + 6 + 8 + 11 = 40 mi',
            'proxy_checkpoint': 'Benchmark 2: 10k Race sub-43:00 (VDOT 49.0 confirmed!).'
        },
        {
            'week': 17, 'phase': 3, 'dates': 'Jan 18 - Jan 24', 'target_miles': 50,
            'long_run': '18 miles steady with rolling elevation (fuel at 40 & 80 min)',
            'midweek_key': '10 miles total: 3 x 2 miles @ 7:05/mi (2 min rest)',
            'structure': 'Mon: Rest | Tue: 10mi (3x2mi tempo) | Wed: 10mi (aerobic) | Thu: 7mi (easy) | Fri: Rest | Sat: 18mi (Long Run) | Sun: 5mi (recovery)',
            'breakdown': '10 + 10 + 7 + 18 + 5 = 50 mi',
            'proxy_checkpoint': 'Post-10k aerobic efficiency and cardiac stability.'
        },
        {
            'week': 18, 'phase': 3, 'dates': 'Jan 25 - Jan 31', 'target_miles': 52,
            'long_run': '16 miles with fast finish (final 4 miles @ 7:20/mi)',
            'midweek_key': '11 miles total: 4 x 1.5 miles @ 6:58-7:02/mi (90s rest)',
            'structure': 'Mon: Rest | Tue: 11mi (T-intervals) | Wed: 11mi (aerobic) | Thu: 8mi (easy) | Fri: Rest | Sat: 16mi (Fast-Finish Long Run) | Sun: 6mi (recovery)',
            'breakdown': '11 + 11 + 8 + 16 + 6 = 52 mi',
            'proxy_checkpoint': 'Fast-finish cardiac drift under cumulative fatigue. End caloric deficit after this week.'
        },

        # Phase 4: Weeks 19-24 (Marathon-Specific MP Blocks & Half Marathon)
        {
            'week': 19, 'phase': 4, 'dates': 'Feb 01 - Feb 07', 'target_miles': 54,
            'long_run': '18 miles with 6 miles @ Goal MP (7:26/mi, miles 10–16)',
            'midweek_key': '11 miles total: 10.4mi aerobic + 6 x 20s (~100m) turnover strides @ 5:30–5:50/mi (walk-back 45–60s to <125 bpm)',
            'structure': 'Mon: Rest | Tue: 11mi (aerobic + strides) | Wed: 11mi (aerobic base) | Thu: 8mi (easy) | Fri: Rest | Sat: 18mi (Long Run w/ 6mi MP) | Sun: 6mi (recovery)',
            'breakdown': '11 + 11 + 8 + 18 + 6 = 54 mi',
            'proxy_checkpoint': 'MP HR Convergence: verify HR < 156 bpm during 6mi @ 7:26.'
        },
        {
            'week': 20, 'phase': 4, 'dates': 'Feb 08 - Feb 14', 'target_miles': 48,
            'long_run': '15 miles easy (Down-week before Half Marathon peak)',
            'midweek_key': '9 miles total: 4 x 1 mile @ 6:55-7:00/mi (75s rest)',
            'structure': 'Mon: Rest | Tue: 9mi (sharp intervals) | Wed: 11mi (aerobic) | Thu: 7mi (easy) | Fri: Rest | Sat: 15mi (Long Run) | Sun: 6mi (recovery)',
            'breakdown': '9 + 11 + 7 + 15 + 6 = 48 mi',
            'proxy_checkpoint': 'Muscular freshness check before Half Marathon test.'
        },
        {
            'week': 21, 'phase': 4, 'dates': 'Feb 15 - Feb 21', 'target_miles': 52,
            'long_run': '16 miles steady aerobic with 3 miles @ 7:20/mi finish',
            'midweek_key': '11 miles total: 2 x 3 miles @ 7:10/mi (3 min rest)',
            'structure': 'Mon: Rest | Tue: 11mi (tempo workout) | Wed: 11mi (aerobic) | Thu: 8mi (easy) | Fri: Rest | Sat: 16mi (Progressive Long Run) | Sun: 6mi (recovery)',
            'breakdown': '11 + 11 + 8 + 16 + 6 = 52 mi',
            'proxy_checkpoint': 'Half Marathon race pacing rehearsal (7:05-7:08/mi pace feel).'
        },
        {
            'week': 22, 'phase': 4, 'dates': 'Feb 22 - Feb 28', 'target_miles': 42,
            'long_run': '16.5 miles total: Half Marathon Tune-Up Race (2mi warm + 13.1mi Race + 1.4mi easy cool)',
            'midweek_key': '8 miles total: 5 miles easy with 4 x 30s openers',
            'structure': 'Mon: Rest | Tue: 8mi (easy) | Wed: 8mi (easy + strides) | Thu: 5.5mi (easy) | Fri: Rest | Sat: 4mi (shakeout) | Sun: 16.5mi (Half Marathon Race Day)',
            'breakdown': '8 + 8 + 5.5 + 4 + 16.5 = 42 mi',
            'proxy_checkpoint': 'Benchmark 3 (CRITICAL): Sub-1:33:30 confirms sub-3:15 VDOT (50.5). ⚠️ NOTICE: Begin preparing to cycle off creatine at conclusion of Phase 4.'
        },
        {
            'week': 23, 'phase': 4, 'dates': 'Mar 01 - Mar 07', 'target_miles': 50,
            'long_run': '15 miles easy-to-steady recovery long run',
            'midweek_key': '10 miles steady aerobic with rolling terrain',
            'structure': 'Mon: Rest | Tue: 10mi (aerobic) | Wed: 11mi (aerobic base) | Thu: 8mi (easy) | Fri: Rest | Sat: 15mi (Long Run) | Sun: 6mi (recovery)',
            'breakdown': '10 + 11 + 8 + 15 + 6 = 50 mi',
            'proxy_checkpoint': 'Post-half marathon recovery. 🛑 CREATINE REMINDER 1: Cycle off creatine now (allows 6-8 weeks to shed 3-5 lbs of cellular water weight before Vancouver).'
        },
        {
            'week': 24, 'phase': 4, 'dates': 'Mar 08 - Mar 14', 'target_miles': 54,
            'long_run': '18 miles with 8 miles @ Goal MP (7:26/mi, miles 8–16)',
            'midweek_key': '11 miles total: 4 x 1.5 miles @ 6:55-7:00/mi (90s rest)',
            'structure': 'Mon: Rest | Tue: 11mi (T-intervals) | Wed: 11mi (aerobic base) | Thu: 8mi (easy) | Fri: Rest | Sat: 18mi (Long Run w/ 8mi MP) | Sun: 6mi (recovery)',
            'breakdown': '11 + 11 + 8 + 18 + 6 = 54 mi',
            'proxy_checkpoint': 'Transition into Peak Block: holding 7:26 for 8 continuous miles. 🛑 CREATINE REMINDER 2: Confirm zero creatine supplementation. Monitor hydration & electrolytes.'
        },

        # Phase 5: Weeks 25-28 (Peak Volume & Vancouver Simulation)
        {
            'week': 25, 'phase': 5, 'dates': 'Mar 15 - Mar 21', 'target_miles': 56,
            'long_run': '20 miles: Vancouver Dress Rehearsal (8mi easy + 10mi @ 7:26 MP + 2mi cool)',
            'midweek_key': '11 miles total: 5 x 1 mile @ 6:58/mi (60s rest)',
            'structure': 'Mon: Rest | Tue: 11mi (T-intervals) | Wed: 11mi (aerobic) | Thu: 8mi (easy) | Fri: Rest | Sat: 20mi (Vancouver Dress Rehearsal) | Sun: 6mi (recovery)',
            'breakdown': '11 + 11 + 8 + 20 + 6 = 56 mi',
            'proxy_checkpoint': 'Full race simulation: shoes, gels (every 35 min), sodium, HR < 155 bpm across 10mi @ MP. 🛑 CREATINE REMINDER 3: Water wash-out active. Expect scale weight drop of 3-5 lbs without muscle loss.'
        },
        {
            'week': 26, 'phase': 5, 'dates': 'Mar 22 - Mar 28', 'target_miles': 52,
            'long_run': '17 miles with alternating miles (4mi easy + 4x[1mi @ 7:20 MP / 1mi @ 8:15] + 5mi easy/cool)',
            'midweek_key': '10 miles total: 9.4mi easy + 6 x 20s (~100m) strides @ 5:30–5:50/mi (walk-back 45–60s to <125 bpm)',
            'structure': 'Mon: Rest | Tue: 10mi (aerobic + strides) | Wed: 11mi (steady aerobic) | Thu: 8mi (easy) | Fri: Rest | Sat: 17mi (Alternating Long Run) | Sun: 6mi (recovery)',
            'breakdown': '10 + 11 + 8 + 17 + 6 = 52 mi',
            'proxy_checkpoint': 'Lactate clearance under alternating pace surges.'
        },
        {
            'week': 27, 'phase': 5, 'dates': 'Mar 29 - Apr 04', 'target_miles': 56,
            'long_run': '20 miles Peak Vancouver Simulation (5mi easy rolling + 1mi Camosun climb + 2mi Marine Dr descent @ 7:20-7:25 + 10mi flat Seawall @ 7:24-7:26 MP + 2mi cool)',
            'midweek_key': '11 miles total: 2 x 3 miles @ 7:15/mi (3 min rest)',
            'structure': 'Mon: Rest | Tue: 11mi (tempo workout) | Wed: 11mi (aerobic base) | Thu: 8mi (easy) | Fri: Rest | Sat: 20mi (Peak Simulation Long Run) | Sun: 6mi (recovery)',
            'breakdown': '11 + 11 + 8 + 20 + 6 = 56 mi',
            'proxy_checkpoint': 'Aerobic decoupling on 20 miles (Target < 4.5%, ≤ 3h on feet). Peak volume achieved!'
        },
        {
            'week': 28, 'phase': 5, 'dates': 'Apr 05 - Apr 11', 'target_miles': 50,
            'long_run': '15 miles steady with 4 miles @ 7:26 MP in middle',
            'midweek_key': '10 miles total: 4 x 1 mile @ 7:00/mi (75s rest)',
            'structure': 'Mon: Rest | Tue: 10mi (cruise intervals) | Wed: 11mi (aerobic) | Thu: 8mi (easy) | Fri: Rest | Sat: 15mi (Steady w/ 4mi MP) | Sun: 6mi (recovery)',
            'breakdown': '10 + 11 + 8 + 15 + 6 = 50 mi',
            'proxy_checkpoint': 'Final high-volume stimulus before entering the 3-week taper. 🛑 CREATINE REMINDER 4: Verify 100% creatine wash-out complete. Target body weight: 168-172 lbs.'
        },

        # Phase 6: Weeks 29-31 (Sharpening, Taper & Vancouver Race)
        {
            'week': 29, 'phase': 6, 'dates': 'Apr 12 - Apr 18', 'target_miles': 40,
            'long_run': '14 miles with 4 miles @ 7:26 Goal MP (Taper Week 1 - 75% volume)',
            'midweek_key': '8 miles total: 3 x 1 mile @ 7:00/mi (2 min rest)',
            'structure': 'Mon: Rest | Tue: 8mi (3x1mi T-intervals) | Wed: 8mi (aerobic base) | Thu: 6mi (easy) | Fri: Rest | Sat: 14mi (Long Run w/ 4mi MP) | Sun: 4mi (recovery)',
            'breakdown': '8 + 8 + 6 + 14 + 4 = 40 mi',
            'proxy_checkpoint': 'Taper feeling: legs should begin feeling springy and rested.'
        },
        {
            'week': 30, 'phase': 6, 'dates': 'Apr 19 - Apr 25', 'target_miles': 28,
            'long_run': '9 miles easy with 2 miles @ 7:26 MP (Taper Week 2 - 55% volume)',
            'midweek_key': '6 miles total: 4 miles easy + 4 x 400m @ 6:50/mi (sharpness)',
            'structure': 'Mon: Rest | Tue: 6mi (aerobic + 400s) | Wed: 6mi (easy) | Thu: 4mi (easy) | Fri: Rest | Sat: 9mi (easy w/ 2mi MP) | Sun: 3mi (recovery)',
            'breakdown': '6 + 6 + 4 + 9 + 3 = 28 mi',
            'proxy_checkpoint': 'Resting HR drop and sleep quality optimization.'
        },
        {
            'week': 31, 'phase': 6, 'dates': 'Apr 26 - May 02', 'target_miles': 17,
            'long_run': '🌟 Sunday: BMO Vancouver Marathon 2027 (26.2 miles @ 7:26/mi ➔ 3:15:00 Goal)',
            'midweek_key': 'Race week taper shakeouts: Tue 5mi, Wed 4mi, Thu 4mi w/ strides, Sat 3mi shakeout',
            'structure': 'Mon: Rest | Tue: 5mi (easy) | Wed: 4mi (easy) | Thu: 4mi (easy w/ strides) | Fri: Rest | Sat: 3mi (shakeout) | Sun: 1mi (warmup) [+ 26.2mi Race Day]',
            'breakdown': '5 + 4 + 4 + 3 + 1 = 17 mi (Pre-Race Taper) + 26.2 mi Marathon',
            'proxy_checkpoint': 'Pacing execution: respect Camosun Hill, cruise Spanish Banks & Kitsilano, metronome Seawall, kick to 3:14:xx finish.'
        }
    ]

    for w in raw_weeks:
        details = get_vancouver_daily_details(w['week'], w)
        w['daily_details'] = details
        # Synchronize weekly summary structure and breakdown to reflect Zero Double Days
        parts = []
        nums = []
        for d in details:
            if d['miles'] == 0:
                if d.get('lifting_type'):
                    if 'Leg' in d['lifting_type']:
                        short_lift = 'Legs 1/2w'
                    elif 'Upper' in d['lifting_type']:
                        short_lift = 'Upper Body'
                    else:
                        short_lift = 'Core'
                    parts.append(f"{d['day']}: Rest ({short_lift})")
                else:
                    parts.append(f"{d['day']}: Rest")
            else:
                w_short = d['workout'].split(' • ')[0].split(' + ')[0].split('(')[0].strip()
                m_val = int(d['miles']) if float(d['miles']).is_integer() else d['miles']
                parts.append(f"{d['day']}: {m_val}mi ({w_short})")
                nums.append(f"{m_val}")
        w['structure'] = " | ".join(parts)
        if w['week'] == 31:
            w['breakdown'] = " + ".join(nums) + f" = 17 mi (+ 26.2mi Race Day)"
        else:
            w['breakdown'] = " + ".join(nums) + f" = {w['target_miles']} mi"

    return raw_weeks

def get_vancouver_daily_details(week_num, week_dict):
    """
    Generates the 7 daily workouts for Vancouver week_num and enriches with strength training.
    """
    structure_str = week_dict['structure']
    # Example format: Mon: Rest | Tue: 6mi (easy + strides) | Wed: 7mi (aerobic base) | Thu: 5mi (easy) | Fri: Rest | Sat: 9mi (Long Run) | Sun: 5mi (recovery)
    day_parts = [p.strip() for p in structure_str.split('|')]
    
    day_map = {
        'Mon': 'Monday', 'Tue': 'Tuesday', 'Wed': 'Wednesday', 'Thu': 'Thursday',
        'Fri': 'Friday', 'Sat': 'Saturday', 'Sun': 'Sunday'
    }

    days = []
    for part in day_parts:
        if ':' not in part:
            continue
        d_abbr, d_desc = part.split(':', 1)
        d_abbr = d_abbr.strip()
        d_desc = d_desc.strip()
        
        miles = 0
        workout_name = d_desc
        pace_str = "8:45 – 9:15 / mi"
        hr_zone_str = "Zone 2 (135 – 144 bpm)"
        purpose_str = "Aerobic endurance adaptation."
        desc_str = d_desc

        if 'Rest' in d_desc:
            miles = 0
            if d_abbr == 'Mon':
                workout_name = "Rest from Running • 🏋️ Bi-Weekly Heavy Leg Strength" if week_num % 2 == 1 else "Rest from Running • 🧘 Core & Pelvic Hip Stability"
                pace_str = "Rest / Gym"
                hr_zone_str = "Rest / Gym (< 130 bpm ceiling)"
                purpose_str = "Targeted neuromuscular recruitment and eccentric resilience without running impact."
                if week_num % 2 == 1:
                    desc_str = "Non-running day: Heavy Resistance Lower-Body (low reps 3–5, 75–80% 1RM, explosive intent: Trap bar deadlifts 3x5, Bulgarian split squats 3x6/leg, standing heavy calf raises 3x10, box jumps 3x5). Done on Monday to guarantee legs are 100% recovered for Saturday's long run. Zero running today."
                else:
                    desc_str = "Non-running day: Core & Pelvic Hip Stability (Copenhagen adductor planks 3x20s/side, side planks with leg lift 3x30s, single-leg RDLs 3x8/leg, banded glute bridges 3x12). Zero running today."
            elif d_abbr == 'Thu':
                workout_name = "Rest from Running • Upper Body & Core Strength"
                pace_str = "Rest / Gym"
                hr_zone_str = "Rest / Gym (< 130 bpm ceiling)"
                purpose_str = "Upper body posture, anti-extension core endurance, and quad recovery."
                desc_str = "Non-running day: Upper Body Push/Pull + Anti-Extension Core (Dumbbell bench/overhead press 3x8, pull-ups/lat pulldowns 3x8, cable rows 3x10, Pallof press 3x12/side, deadbugs 3x10/side). Zero heavy leg loading ensures legs stay 100% fresh for Friday shakeout and Saturday long run. Zero running today."
            else:
                workout_name = "Rest & Recovery"
                pace_str = "Rest / Mobility"
                hr_zone_str = "Rest (< 100 bpm)"
                purpose_str = "Cellular repair and musculoskeletal remodeling."
                desc_str = "Non-running day. Foam roll calves, hamstrings, and IT bands. Hydrate with electrolytes."
        elif 'mi' in d_desc:
            try:
                m_part = d_desc.split('mi')[0].strip()
                miles = float(m_part)
                workout_name = d_desc.split('(', 1)[1].replace(')', '').strip().title() if '(' in d_desc else d_desc
            except:
                miles = 0

            # Refine specific running days
            if d_abbr == 'Tue':
                if 'Time Trial' in d_desc or 'TT' in d_desc:
                    pace_str = "Warmup/Cool: 8:45 – 9:15 / mi | 5K All-Out TT: 6:50 – 6:55 / mi (Sub-21:30 Goal)"
                    hr_zone_str = "Warmup: Zone 2 (< 144 bpm) | 5K TT: Zone 5 (> 168 bpm)"
                    purpose_str = "Maximal aerobic capacity (VO2max) and threshold benchmark test."
                    desc_str = "1. Warm-Up: 2.0 mi progressive easy jog with 4 x 20-second strides.\n2. 5K Benchmark: 3.1 miles all-out time trial effort (target: sub-21:30, 6:50–6:55/mi average). Flat course or track required.\n3. Cool-Down: 2.9 miles very easy recovery jog."
                elif 'Interval' in d_desc or 'cruise' in d_desc.lower() or 'T-intervals' in d_desc or 'intervals' in d_desc.lower() or '2x' in d_desc.lower() or '3x' in d_desc.lower() or 'sharp' in d_desc.lower() or '400s' in d_desc.lower():
                    raw_midweek = week_dict.get('midweek_key', d_desc)
                    quality_spec = raw_midweek.split(':', 1)[1].strip() if ':' in raw_midweek else raw_midweek
                    if '400s' in d_desc.lower():
                        pace_str = "Warmup/Cool: 8:45 – 9:15 / mi | 400m Reps: 6:50 / mi | Recovery: 200m easy jog"
                        hr_zone_str = "Warmup: Zone 2 (< 142 bpm) | 400s: Crisp Taper Sharpness (< 162 bpm)"
                        purpose_str = "Taper neuromuscular sharpening without metabolic fatigue."
                        desc_str = (
                            f"1. Warm-Up: 2.0 mi easy jog (9:00/mi, HR < 138 bpm) + 5 min dynamic mobility.\n"
                            f"2. Quality Work: {quality_spec} — smooth, springy turnover with full 200m jog recovery (HR < 135 bpm).\n"
                            f"3. Cool-Down: 1.5–2.0 mi easy flush jog home (HR < 138 bpm)."
                        )
                    else:
                        pace_str = "Warmup/Cool: 8:40 – 9:10 / mi | Threshold Reps: 7:00 – 7:10 / mi | Recovery Jogs: 9:45 – 10:15 / mi"
                        hr_zone_str = "Warmup: Zone 2 (132–142 bpm) | Threshold: Zone 4 (158 – 164 bpm) | Recovery: < 140 bpm"
                        purpose_str = "Lactate threshold velocity expansion and clearance rate."
                        desc_str = (
                            f"1. Warm-Up: 1.5 – 2.0 mi progressive easy jog down to the flat path (9:15 down to 8:40/mi, HR < 142 bpm) + 5 min dynamic mobility.\n"
                            f"2. Quality Work: {quality_spec} at strict lactate threshold effort (HR 158–164 bpm). Maintain relaxed shoulders, snappy 180+ spm cadence.\n"
                            f"3. Recovery Jogs: Light rhythmic jog (~9:45–10:15/mi) between reps per the prescription above—keep legs turning over smoothly so HR drops under 140 bpm without stiffening up.\n"
                            f"4. Cool-Down: 1.0 – 1.5 mi easy flush (9:00–9:30/mi on the flat path, then surrender pace on the final climb home to keep HR < 142 bpm)."
                        )
                elif 'tempo' in d_desc.lower():
                    raw_midweek = week_dict.get('midweek_key', d_desc)
                    quality_spec = raw_midweek.split(':', 1)[1].strip() if ':' in raw_midweek else raw_midweek
                    pace_str = "Warmup/Cool: 8:40 – 9:10 / mi | Continuous Tempo: 7:15 / mi"
                    hr_zone_str = "Warmup: Zone 2 (136–144 bpm) | Continuous Tempo: Zone 4 (158 – 162 bpm)"
                    purpose_str = "Sustained lactate threshold clearance and aerobic power."
                    desc_str = (
                        f"1. Warm-Up: 2.0 – 2.5 mi progressive easy jog down to the flat path (9:15 down to 8:40/mi, HR < 142 bpm) + 5 min dynamic mobility.\n"
                        f"2. Continuous Tempo: {quality_spec}. Zero recovery stops—lock into an even, rhythmic threshold cruise with relaxed shoulders and 180+ spm cadence.\n"
                        f"3. Cool-Down: 2.0 – 2.5 mi easy flush (9:00–9:30/mi on the flat path, then surrender pace on the final climb home to keep HR < 142 bpm)."
                    )
                elif 'strides' in d_desc.lower() or 'surges' in d_desc.lower():
                    base_miles = round(miles - 0.6, 1)
                    pace_str = f"Base: 8:35 – 9:05 / mi | 6 Strides: 5:30 – 5:50 / mi (~20-22s / 100m)"
                    hr_zone_str = "Zone 2 Base (136 – 144 bpm) | Strides: Walk-back to < 125 bpm"
                    purpose_str = "Neuromuscular turnover, motor unit recruitment, and running economy on fresh legs."
                    desc_str = (
                        f"1. Continuous Base: {base_miles} mi continuous easy aerobic running at 8:35–9:05/mi in Zone 2 (136–144 bpm). Settle into a relaxed conversational rhythm.\n"
                        f"2. Snappy Strides: Over the final 0.6 mi on a flat, unobstructed stretch, execute 6 x 100m smooth accelerations reaching mile speed (5:30–5:50/mi, ~20–22s per 100m).\n"
                        f"3. Recovery: Walk back for 45–60 sec between each stride to allow heart rate to drop below 125 bpm before launching the next rep. Do not rush into the next stride.\n"
                        f"4. Form Focus: Tall posture, high knee drive, relaxed shoulders/jaw, light midfoot ground strike."
                    )
                else:
                    pace_str = "8:35 – 9:00 / mi continuous"
                    hr_zone_str = "Zone 2 (136 – 144 bpm)"
                    purpose_str = "Aerobic base and running efficiency."
                    desc_str = f"Steady continuous aerobic run: {d_desc}. Maintain smooth cadence (176–180 spm) and strictly cap HR at 144 bpm."

            elif d_abbr == 'Wed':
                pace_str = "8:30 – 8:55 / mi continuous"
                hr_zone_str = "Zone 2 Aerobic Base (132 – 142 bpm ceiling)"
                purpose_str = "Mitochondrial density, capillary bed expansion, and fatigue resistance."
                fuel_note = " 🥣 FUELING: Light fed (30–40g carbs 45 min pre-run) for weekday runs ≥ 9 miles." if miles >= 9 else ""
                desc_str = (
                    f"1. First 2 Miles: Settle into continuous Zone 2 at 8:45–8:55/mi (HR 132–138 bpm).\n"
                    f"2. Main Miles: Cruise at 8:30–8:45/mi on flats and downhills. On rolling Seattle climbs, surrender pace and cap HR strictly at 142 bpm.\n"
                    f"3. Final 0.5 Mile: Ease into a relaxed cool-down flush at 9:00/mi. Midweek endurance anchor: {d_desc}.{fuel_note}"
                )

            elif d_abbr == 'Thu':
                pace_str = "9:00 – 9:30 / mi continuous"
                hr_zone_str = "Zone 1 / Low Zone 2 (< 135 bpm ceiling)"
                purpose_str = "Metabolic byproduct flushing and active recovery."
                desc_str = f"Gentle recovery jog: {d_desc}. Keep stride light, cadence relaxed, and effort conversational."

            elif d_abbr == 'Fri':
                pace_str = "9:00 – 9:30 / mi continuous"
                hr_zone_str = "Zone 1 (< 135 bpm ceiling, avg ~128–130 bpm)"
                purpose_str = "Capillary flushing and neuromuscular priming for Saturday's anchor."
                desc_str = (
                    f"1. Route: Choose flat terrain (avoid heavy hill climbs).\n"
                    f"2. Effort: Relaxed conversational recovery run: {d_desc}. Keep stride light and cadence snappy (175–180 spm).\n"
                    f"3. Heart Rate: Strictly under 135 bpm. ZERO lifting today — preserve 100% of leg glycogen for Saturday."
                )

            elif d_abbr == 'Sat':
                if week_num == 31:
                    pace_str = "9:30 / mi shakeout"
                    hr_zone_str = "Zone 1 (< 130 bpm)"
                    purpose_str = "Pre-race nervous system activation."
                    desc_str = "3 miles very light shakeout with 4 x 20-second strides in Vancouver. Rest and carbo-load."
                elif 'Dress Rehearsal' in d_desc or 'MP' in d_desc:
                    lr_spec = week_dict.get('long_run', d_desc)
                    pace_str = "Easy: 8:40 – 8:55 / mi | MP Blocks: 7:26 / mi"
                    hr_zone_str = "Zone 2 (134–144 bpm) / MP Zone 3 (151–155 bpm)"
                    purpose_str = "Marathon pace economy and in-race fueling dress rehearsal."
                    desc_str = (
                        f"1. Structure: {lr_spec}.\n"
                        f"2. Warm-in Miles: Settle into relaxed Zone 2 at 8:40–8:55/mi (HR 134–144 bpm).\n"
                        f"3. Marathon Pace Block: Lock into goal Vancouver MP (7:26/mi) with metronome cadence (180+ spm, HR 151–155 bpm).\n"
                        f"4. Fueling & Gear: Full race breakfast 60–90 min before; 1 gel every 35–40 min with water + sodium. Wear race kit and race shoes."
                    )
                elif 'Simulation' in d_desc:
                    lr_spec = week_dict.get('long_run', d_desc)
                    pace_str = "Easy: 8:40 – 8:55 / mi | Descent: 7:20 – 7:25 / mi | Seawall MP: 7:24 – 7:26 / mi"
                    hr_zone_str = "Zone 2 (134–144 bpm) | Climb < 158 bpm | Seawall MP Zone 3 (151–155 bpm)"
                    purpose_str = "Peak Vancouver course simulation (Camosun climb + NW Marine Dr descent + flat Seawall MP block)."
                    desc_str = (
                        f"1. Structure: {lr_spec} (cap total time ≤ 3h00m).\n"
                        f"2. Camosun Climb Sim: 1 mi steep climb by effort (HR < 158 bpm, ~8:10/mi) without redlining.\n"
                        f"3. Marine Dr Descent Sim: 2 mi controlled downhill at 7:20–7:25/mi — lean from ankles, cadence >180 spm to spare quads.\n"
                        f"4. Seawall Flat MP Sim: 10 mi continuous flat at 7:24–7:26/mi (HR 151–155 bpm), followed by 2 mi easy cool-down.\n"
                        f"5. Fueling: Race breakfast 90 min pre-run; 1 gel every 35–40 min with water + electrolytes."
                    )
                elif 'Fast-Finish' in d_desc or 'Progressive' in d_desc:
                    lr_spec = week_dict.get('long_run', d_desc)
                    pace_str = "Easy Base: 8:40 – 9:00 / mi | Fast Finish: 7:20 / mi"
                    hr_zone_str = "Zone 2 (134–144 bpm) | Fast Finish: Zone 3 (152–158 bpm)"
                    purpose_str = "Late-run fatigue resistance and marathon-pace recruitment on tired legs."
                    desc_str = (
                        f"1. Structure: {lr_spec}.\n"
                        f"2. Main Miles: Cruise comfortably in Zone 2 (8:40–9:00/mi, HR 134–144 bpm) to conserve glycogen.\n"
                        f"3. Fast-Finish Block: Smoothly shift down to 7:20/mi on flat terrain for the prescribed closing miles (HR 152–158 bpm, cadence 180+ spm).\n"
                        f"4. Fueling: Pre-run carbs 45–60 min before; 1 gel every 40 min with water."
                    )
                elif 'Alternating' in d_desc:
                    lr_spec = week_dict.get('long_run', d_desc)
                    pace_str = "Float Miles: 8:15 / mi | On Miles: 7:20 / mi | Easy Warm/Cool: 8:45 – 9:05 / mi"
                    hr_zone_str = "On Miles: Zone 3 (152–156 bpm) | Float Miles: Zone 2 (142–146 bpm)"
                    purpose_str = "Lactate shuttling and clearance under alternating marathon-pace surges."
                    desc_str = (
                        f"1. Structure: {lr_spec}.\n"
                        f"2. Warm-In: 4 mi easy aerobic (8:45–9:05/mi, HR < 142 bpm).\n"
                        f"3. Alternating Block: 4 x [1 mi @ 7:20/mi MP surge / 1 mi @ 8:15/mi steady float] — keep floats honest so lactate clears actively.\n"
                        f"4. Cool-Down & Fueling: 5 mi relaxed easy aerobic finish; 1 gel every 35–40 min with water."
                    )
                else:
                    pace_str = "8:40 – 9:15 / mi continuous"
                    hr_zone_str = "Zone 2 (134 – 144 bpm ceiling)"
                    purpose_str = "Long aerobic endurance and fat oxidation."
                    fueling_note = " 🥣 FUELING: Pre-run carbs 45-60 min before (toast/banana + espresso); 1 gel every 40-45 mins with water to train gut." if week_num >= 7 else " ☕ FUELING: Fasted on espresso/water is optimal for aerobic base adaptation (under 90 mins)."
                    desc_str = (
                        f"1. Miles 0.0 – 2.0: Warm-in cruise at 9:00–9:15/mi (Low Zone 2: 132–138 bpm).\n"
                        f"2. Main Miles: Settle into 8:40–8:55/mi (Zone 2: 134–144 bpm). Cap HR strictly at 144 bpm on hills.\n"
                        f"3. Final Miles: Maintain relaxed shoulders and upright posture through completion. {d_desc}.{fueling_note}"
                    )

            elif d_abbr == 'Sun':
                if week_num == 31:
                    miles = 27.2 # 1mi warmup + 26.2mi race
                    workout_name = "🌟 BMO Vancouver Marathon 2027"
                    pace_str = "7:26 / mi (3:15:00 Goal)"
                    hr_zone_str = "Zone 3 Aerobic Threshold (151 – 156 bpm)"
                    desc_str = ('Race Morning: Wake up 3.5h before start. Light 0.5–1.0 mi very easy warm-up jog + dynamic drills + 2–3 short strides 20 min before the gun at Queen Elizabeth Park (elevation 152m).\n'
                                'Km 0–8 (Miles 1–5): Gentle descent out of QE Park into Dunbar. Settle into disciplined 7:28–7:30/mi rhythm.\n'
                                'Km 9–10 (Mile 6): Camosun Street Hill climb (~177 ft vertical rise). SURRENDER PACE, HOLD EFFORT! Run by HR (< 158 bpm, ~8:10/mi). Your Seattle training makes this routine.\n'
                                'Km 10–16 (Miles 6.5–10): Pacific Spirit Park & UBC campus. Regroup into 7:24–7:26/mi cruise.\n'
                                'Km 16–18 (Miles 10–11.5): Big descent down NW Marine Drive (-250 ft drop to sea level). Lean forward, light feet (cadence >180 spm), protect your quads!\n'
                                'Km 18–31 (Miles 11.5–19.5): Spanish Banks, Point Grey & Kitsilano. The metronome miles: lock into 7:24–7:26/mi. Gel every 35 mins with water.\n'
                                'Km 31–32 (Miles 19.5–20): Burrard Bridge climb. Drive knees over the crest into West End.\n'
                                'Km 32–40 (Miles 20–25): Stanley Park Seawall flat loop. 9 km of flat ocean-side running. Hold your 7:24/mi line; mental grit wins the race here.\n'
                                'Km 40–42.2 (Miles 25–26.2): Exit seawall onto West Pender Street rise. Empty the tank at 7:15/mi into the downtown Vancouver finish line for 3:14:xx!')
                    purpose_str = "Race day execution: The culmination of 31 weeks of disciplined training!"
                elif '10k' in d_desc.lower():
                    pace_str = "Warm/Cool: 9:00 / mi | 10K Race: 6:50 – 6:55 / mi (Sub-43:00 Goal)"
                    hr_zone_str = "Zone 4–5 Threshold / VO2max (165 – 172 bpm)"
                    purpose_str = "Benchmark 2: Validate VDOT 49.0+ threshold speed with a sub-43:00 10K."
                    desc_str = (
                        "1. Warm-Up: 2.5 mi progressive easy jog + 4 x 20s strides.\n"
                        "2. 10K Race Execution: 6.2 mi all-out controlled race effort targeting 6:50–6:55/mi (< 43:00 finish). Even splits through 5K, push km 7–10.\n"
                        "3. Cool-Down: 2.3 mi very easy flush jog (no extra junk miles on race-fatigued legs)."
                    )
                elif 'Half Marathon' in d_desc:
                    pace_str = "Goal Half Marathon Pace: 7:05 – 7:08 / mi"
                    hr_zone_str = "Zone 4 Threshold (160 – 166 bpm)"
                    purpose_str = "Benchmark 3: Validate 3:15 marathon fitness with a sub-1:33:30 half marathon."
                    desc_str = "Half Marathon Tune-Up Race: 2.0 mi easy warm-up + 4 strides, 13.1 mi race execution (< 1:33:30), 1.4 mi light cool-down. Confirms VDOT 50.5."
                else:
                    pace_str = "9:15 – 9:45 / mi continuous"
                    hr_zone_str = "Zone 1 (< 135 bpm ceiling, avg ~128–130 bpm)"
                    purpose_str = "Active capillary circulation and cumulative fatigue clearance."
                    desc_str = (
                        f"1. Route: Flat route preferred (avoid steep Seattle grades).\n"
                        f"2. Pace: 9:15–9:45/mi. Absolutely no rushing; this is active therapy for legs carrying Saturday fatigue.\n"
                        f"3. Heart Rate: Strictly under 135 bpm. If HR climbs above 135 bpm on a hill, walk until it drops.\n"
                        f"4. Lifting: RUN ONLY — ZERO LIFTING."
                    )

        days.append({
            'day': d_abbr,
            'day_full': day_map.get(d_abbr, d_abbr),
            'miles': miles,
            'workout': workout_name,
            'pace': pace_str,
            'hr_zone': hr_zone_str,
            'purpose': purpose_str,
            'description': desc_str
        })

    enriched = apply_lifting_schedule(week_num, days, total_weeks=31)

    # Custom Maui Vacation Adjustments (Nov 18 - Nov 25, 2026)
    if week_num == 8:
        for d in enriched:
            if d['day'] == 'Mon':
                d['lifting_type'] = '🧘 Core & Pelvic Stability + Optional Upper Body (No Running)'
                d['lifting_exercises'] = 'Copenhagen Adductor Planks (3x20s/side), Side Planks (3x30s), Single-Leg RDLs (3x8/leg), Banded Glute Bridges (3x12) + Optional Dumbbell Press/Pull-ups (3x8) since Thu 11/19 is a travel rest day.'
                d['description'] = 'Non-running day: Core & pelvic hip stability. Optional upper body push/pull today to cover Thursday travel rest day. Zero running.'
            elif d['day'] == 'Wed':
                d['miles'] = 0
                d['workout'] = 'Rest & Travel (Flight to Maui)'
                d['pace'] = 'Rest'
                d['hr_zone'] = 'Rest (< 100 bpm)'
                d['purpose'] = 'Travel recovery and hydration.'
                d['description'] = 'Travel day to Maui (11/18). Complete rest — zero running, zero lifting. Hydrate well on the flight and stretch calves/ankles upon arrival.'
            elif d['day'] == 'Thu':
                d['miles'] = 0
                d['lifting_type'] = None
                d['lifting_exercises'] = None
                d['workout'] = 'Rest & Travel Recovery (Maui)'
                d['pace'] = 'Rest / Mobility'
                d['hr_zone'] = 'Rest (< 100 bpm)'
                d['purpose'] = 'Jet lag / travel recovery before resuming Maui runs.'
                d['description'] = 'Full rest day in Maui (11/19) — zero running, zero lifting. Light walking or beach mobility only.'
            elif d['day'] == 'Fri':
                d['workout'] = 'Aerobic Base (Maui)'
                d['pace'] = '8:45 – 9:25 / mi (adjust for humidity)'
                d['hr_zone'] = 'Zone 2 Aerobic Base (136 – 145 bpm strict ceiling)'
                d['purpose'] = 'Aerobic base restoration in Maui after 2 travel rest days.'
                d['description'] = (
                    '1. Sunrise Start: Run early (6:00–6:30 AM) before tropical heat builds.\n'
                    '2. Heart Rate First: Keep HR strictly between 136–145 bpm, letting pace slow 20–40s/mi in humidity.\n'
                    '3. Fresh Legs: Smooth 8.0-mile aerobic cruise off 2 rest days. ZERO lifting.'
                )
            elif d['day'] == 'Sat':
                d['workout'] = 'Long Run (Maui)'
                d['pace'] = '8:50 – 9:35 / mi (adjust for humidity)'
                d['hr_zone'] = 'Zone 2 (138 – 146 bpm strict ceiling)'
                d['description'] = (
                    '1. Sunrise Start: Begin at 6:00 AM with pre-run carbs + electrolytes; carry water/gels every 35–40 min.\n'
                    '2. HR Discipline: Cap HR strictly at 146 bpm regardless of pace.\n'
                    '3. Flexible Distance: Target 14.0 mi (or trim to 13.0 mi if tropical heat spikes HR early).'
                )
    elif week_num == 9:
        for d in enriched:
            if d['day'] == 'Mon':
                d['lifting_type'] = '🧘 Bodyweight Leg & Core Stability (Maui)'
                d['lifting_exercises'] = 'Bodyweight Bulgarian Split Squats (3x8/leg), Single-Leg RDLs (3x10/leg), Single-Leg Calf Raises (3x12/leg), Planks & Side Planks (3x30s). Zero gym equipment required.'
                d['workout'] = 'Rest from Running • 🧘 Bodyweight Leg & Core Stability'
                d['description'] = 'Non-running day in Maui: Hotel/condo-friendly bodyweight single-leg stability and core work. Protects Saturday long run without needing a gym.'
            elif d['day'] == 'Tue':
                d['workout'] = 'Aerobic + Strides (Maui)'
            elif d['day'] == 'Wed':
                d['workout'] = 'Steady Aerobic (Maui Travel Home)'
                d['description'] = (
                    '1. Early Start: Run before heading to the airport (6–9 mi flexible; 7.0 mi target).\n'
                    '2. HR Control: Keep effort steady in Zone 2 (< 145 bpm) in Maui humidity.\n'
                    '3. Travel Prep: Hydrate with electrolytes before the flight back to Seattle.'
                )

    elif week_num == 13:
        # Swapped Wed (12/23) and Thu (12/24): Lift on Wed, 9mi Aerobic Base on Thu
        for d in enriched:
            if d['day'] == 'Wed':
                d['miles'] = 0
                d['lifting_type'] = 'Upper Body & Core Strength (No Running)'
                d['lifting_exercises'] = 'Dumbbell Bench/Overhead Press (3x8), Pull-ups or Lat Pulldowns (3x8), Cable Rows (3x10), Pallof Press (3x12/side), Deadbugs (3x10/side). No heavy leg loading.'
                d['workout'] = 'Rest from Running • Upper Body & Core Strength'
                d['pace'] = 'Rest / Strength'
                d['hr_zone'] = 'Rest / Gym (< 130 bpm)'
                d['purpose'] = 'Upper body muscular endurance and core stability without leg fatigue.'
                d['description'] = 'Non-running day (swapped with Thursday): Upper Body Push/Pull + Anti-Extension Core. Zero heavy leg loading keeps legs fresh for Thursday 9-miler, Friday shakeout, and Saturday long run.'
            elif d['day'] == 'Thu':
                d['miles'] = 9.0
                d['lifting_type'] = None
                d['lifting_exercises'] = None
                d['workout'] = 'Aerobic Base'
                d['pace'] = '8:30 – 8:55 / mi continuous'
                d['hr_zone'] = 'Zone 2 Aerobic Base (136 – 145 bpm strict ceiling)'
                d['purpose'] = 'Mitochondrial density, capillary bed expansion, and fatigue resistance.'
                d['description'] = (
                    '1. First 2 Miles: Settle into continuous Zone 2 at 8:45–8:55/mi (HR 136–140 bpm).\n'
                    '2. Main Miles: Cruise at 8:30–8:45/mi on flats and downhills. On rolling Seattle climbs, surrender pace and cap HR strictly at 145 bpm.\n'
                    '3. Final Climb Home: Surrender pace on the climb back home to keep HR < 145 bpm. (Swapped from Wednesday; RUN ONLY — ZERO LIFTING).'
                )

    return enriched

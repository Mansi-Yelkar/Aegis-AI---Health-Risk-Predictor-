def generate_diet_plan(bmi, sugar_intake, smoking, alcohol):
    """Generate a highly personalized daily diet recommendation based on health metrics."""
    plan = {
        "focus": "Balanced nutrition & metabolic maintenance",
        "breakfast": "Oatmeal with almonds, chia seeds, and sliced banana or berries.",
        "lunch": "Mixed green salad with grilled chicken breast, quinoa, olive oil, and lemon dressing.",
        "dinner": "Baked salmon or tofu with roasted broccoli, cauliflower, and sweet potato mash.",
        "snack": "A handful of raw walnuts, Greek yogurt, or baby carrots with hummus.",
        "tips": []
    }
    
    # Adjust diet plan focus and details based on variables
    if bmi >= 30:
        plan["focus"] = "Calorie-controlled, high-protein & low-glycemic dietary management"
        plan["breakfast"] = "Scrambled egg whites with spinach and avocado, or a protein-rich plant shake."
        plan["lunch"] = "Warm grilled chicken salad, spinach, shredded carrots, pumpkin seeds, and light vinaigrette."
        plan["dinner"] = "Steamed cod fish or tempeh with a generous portion of asparagus and sautéed kale."
        plan["snack"] = "Slices of cucumber, celery sticks with almond butter, or boiled egg whites."
        plan["tips"].append("Restrict simple refined carbohydrates, white breads, and high-fat deep-fried foods.")
    elif bmi >= 25:
        plan["focus"] = "Moderate-calorie, fiber-rich & metabolic optimization diet"
        plan["breakfast"] = "Whole-wheat toast with mashed avocado, cherry tomatoes, and poached egg."
        plan["lunch"] = "Turkey breast or chickpea wrap loaded with cucumber, spinach, and Greek yogurt dressing."
        plan["dinner"] = "Stir-fried beef or lean pork loin with mixed vegetables (bell peppers, green beans, carrots)."
        plan["snack"] = "An apple with a small tablespoon of peanut butter, or unsalted mixed nuts."
        plan["tips"].append("Focus on portion control and swap white rice/pasta with whole grains like brown rice or barley.")
    elif bmi < 18.5:
        plan["focus"] = "Nutrient-dense, healthy-fat & calorie-positive weight optimization diet"
        plan["breakfast"] = "Greek yogurt parfait with honey, granola, mixed berries, and walnut crumbles."
        plan["lunch"] = "Brown rice bowl with black beans, roasted corn, guacamole, salsa, and grilled chicken or beef strips."
        plan["dinner"] = "Pan-seared salmon with wild rice, steamed spinach, and half an avocado."
        plan["snack"] = "Protein shake with milk/banana/peanut butter, or dates stuffed with almond butter."
        plan["tips"].append("Increase caloric density using healthy fats (avocado, nuts, seeds) and avoid skipping meals.")

    # Sugar Intake checks
    if sugar_intake == "high":
        plan["tips"].append("CRITICAL: Eliminate soft drinks, sugary teas, baked items, and check nutrition labels for hidden sugars.")
        if bmi >= 25:
            plan["snack"] = "Raw baby carrots or celery sticks with peanut butter (completely sugar-free)."
    elif sugar_intake == "medium":
        plan["tips"].append("Minimize added sugars in daily meals, replacing them with natural whole fruits.")

    # Smoking / Alcohol modifications
    if smoking == 1:
        plan["tips"].append("Boost antioxidant intake: Consume more vitamin C-rich foods (oranges, strawberries, bell peppers, kiwi) to combat oxidative cell damage caused by tobacco smoke.")
    if alcohol == 1:
        plan["tips"].append("Increase daily hydration: Drink at least 3-4 liters of water. Supplement diet with complex B-vitamins (whole grains, leafy greens, legumes) to support liver metabolism.")

    return plan

def generate_exercise_plan(current_exercise, bmi):
    """Generate a target weekly cardiovascular and strength training plan based on current activity."""
    plan = {
        "title": "Wellness Active Routine",
        "description": "Designed to maintain energy and tone muscles.",
        "weekly_schedule": []
    }
    
    # Base weekly routine on current exercise frequency
    if current_exercise == 0:  # None
        plan["title"] = "Sedentary Rehabilitation & Light Mobility Routine"
        plan["description"] = "A gentle, low-impact starting plan to restore mobility, build cardiovascular endurance safely, and avoid joint strain."
        plan["weekly_schedule"] = [
            {"days": "Mon, Wed, Fri", "routine": "20-minute slow-paced outdoor walk + 10 minutes of full-body dynamic stretching."},
            {"days": "Tue, Thu", "routine": "Light joint mobility exercises (shoulder rolls, gentle torso twists, hamstring stretches)."},
            {"days": "Sat, Sun", "routine": "Rest & passive recovery (leisurely walk allowed)."}
        ]
    elif current_exercise == 1:  # Low
        plan["title"] = "Active Beginner Endurance Builder"
        plan["description"] = "Designed to steadily transition your body into aerobic fitness and build base muscular resilience."
        plan["weekly_schedule"] = [
            {"days": "Mon, Wed", "routine": "30-minute brisk walk (heart rate slightly elevated) + 5 minutes of cool-down stretches."},
            {"days": "Tue, Fri", "routine": "Bodyweight strength exercises: 2 sets of 10 squats, 10 wall push-ups, and a 20-second plank."},
            {"days": "Thu, Sat", "routine": "20 minutes of light cycling or swimming, or active outdoor gardening."},
            {"days": "Sun", "routine": "Rest & dynamic stretching."}
        ]
    elif current_exercise == 2:  # Medium
        plan["title"] = "Intermediate Conditioning & Muscular Tone"
        plan["description"] = "A balanced approach incorporating compound strength training and aerobic zone cardiovascular training."
        plan["weekly_schedule"] = [
            {"days": "Mon, Thu", "routine": "40-minute moderate jogging, cycling, or elliptical trainer work in aerobic Zone 2."},
            {"days": "Tue, Fri", "routine": "Full-body strength: 3 sets of 12 bodyweight squats, 10 push-ups, 12 dumbbell lunges, and 45-second planks."},
            {"days": "Wed, Sat", "routine": "Active recovery: 30 minutes of yoga, swimming, or leisurely walking."},
            {"days": "Sun", "routine": "Rest day."}
        ]
    else:  # High
        plan["title"] = "Advanced Fitness Performance & Athletic Power"
        plan["description"] = "High-intensity protocols to optimize athletic endurance, muscular strength, and peak aerobic power."
        plan["weekly_schedule"] = [
            {"days": "Mon, Thu", "routine": "Strength training: 4 sets of 10 weighted squats, 12 dumbbell rows, 10 bench press, and 60-second planks."},
            {"days": "Tue, Fri", "routine": "High-Intensity Interval Training (HIIT): 20 minutes of 30s sprint/30s walk splits + 15 minutes core training."},
            {"days": "Wed, Sat", "routine": "45-minute steady-state aerobic run or swimming splits (challenging pace)."},
            {"days": "Sun", "routine": "Active stretching and complete neurological recovery."}
        ]
        
    # Adjust for high BMI
    if bmi >= 30:
        plan["description"] += " **Safety Note:** Exercises are modified to low-impact (e.g. swimming, stationary bike, walking) to minimize stress on knees and lower back joints."
        for item in plan["weekly_schedule"]:
            item["routine"] = item["routine"].replace("jogging", "swimming or cycling").replace("lunges", "assisted glute bridges")
            
    return plan

def generate_sleep_guidelines(sleep_hours):
    """Provide recommendations to improve sleep hygiene and recovery cycle."""
    guidelines = {
        "status": "Healthy rest window",
        "analysis": "Your sleep hours are within the recommended range. Your body has adequate time for neurological repair and metabolic balancing.",
        "tips": [
            "Maintain a consistent sleep-wake schedule, even on weekends.",
            "Keep the bedroom dark, quiet, and cool (around 65°F / 18°C).",
            "Stop looking at smartphones or tablet screens 45-60 minutes before bedtime."
        ]
    }
    
    if sleep_hours < 5:
        guidelines["status"] = "CRITICAL Sleep Deprivation"
        guidelines["analysis"] = f"A sleep window of {sleep_hours} hours is extremely dangerous for long-term health. It significantly increases cortisol (stress hormone) levels, slows insulin sensitivity, triggers sugar cravings, and raises cardiac risk indices."
        guidelines["tips"].extend([
            "Prioritize sleep as an essential medicine. Block out a mandatory 7-hour bedtime window daily.",
            "Establish a wind-down routine: take a warm shower or read a physical book 30 minutes before bed.",
            "Strictly avoid caffeine, sodas, or pre-workout energy drinks after 2:00 PM.",
            "Consider a white-noise machine and blackout curtains to maximize sleep quality."
        ])
    elif sleep_hours < 7:
        guidelines["status"] = "Sub-optimal Sleep Deficiency"
        guidelines["analysis"] = f"Sleeping {sleep_hours} hours is below the recommended adult biological baseline (7-9 hours). Chronic mild sleep debt slows cognitive reaction, lowers immune functions, and hinders active fat loss.",
        guidelines["tips"].extend([
            "Try to extend your bedtime by just 15-30 minutes starting tonight.",
            "Avoid eating heavy, high-fat, or sugary meals within 3 hours of sleep.",
            "Limit alcohol intake in the evening, as it disrupts essential REM/Deep sleep cycles."
        ])
    elif sleep_hours > 9:
        guidelines["status"] = "Potential Hypersomnia / Oversleeping"
        guidelines["analysis"] = f"A daily sleep average of {sleep_hours} hours is longer than normal biological requirements. Excessive sleeping can sometimes indicate low thyroid levels, chronic exhaustion, sleep apnea, or low mood levels.",
        guidelines["tips"].extend([
            "Consult a physician if you sleep >9 hours regularly and still wake up fatigued.",
            "Ensure you expose your eyes to bright morning daylight within 15 minutes of waking to set your circadian biological clock.",
            "Incorporate a light morning cardiovascular workout to boost neurological alertness."
        ])
        
    return guidelines

def generate_preventive_advice(smoking, alcohol, married):
    """Generate critical preventive advice regarding social, stress, and lifestyle elements."""
    advices = []
    
    if smoking == 1:
        advices.append({
            "topic": "Smoking Cessation Program",
            "criticality": "HIGH",
            "advice": "Nicotine constriction increases blood pressure, damages artery walls, and directly accelerates plaque buildup. Plan a progressive reduction strategy. Use replacement aids (gum, patches) or behavioral therapy. Carbon monoxide levels in your lungs normalize just 24 hours after stopping!"
        })
        
    if alcohol == 1:
        advices.append({
            "topic": "Alcohol Detoxification and Liver Support",
            "criticality": "MODERATE",
            "advice": "Alcohol consumption strains liver detoxification pathways, impairs muscle recovery, and can lead to blood pressure spikes. Limit consumption to standard limits (max 1 drink/day for women, 2/day for men). Introduce at least 4 consecutive alcohol-free days weekly. Increase intake of milk thistle, green tea, and sulfur-rich cruciferous vegetables."
        })
        
    if married == 0:
        advices.append({
            "topic": "Stress Management & Community Support",
            "criticality": "LOW",
            "advice": "According to social healthcare studies, living alone or being single can sometimes correlate with elevated stress biomarkers if social outlets are scarce. Ensure you dedicate quality time to group activities, sports clubs, or volunteer communities to maintain low systemic stress levels."
        })
        
    if not advices:
        advices.append({
            "topic": "General Maintenance",
            "criticality": "LOW",
            "advice": "Fantastic work! You have avoided major toxic habit triggers (smoking and heavy alcohol use). Keep focusing on high-quality nutrition, regular cardiovascular movement, and deep, restorative sleep to keep your cardiovascular age low."
        })
        
    return advices

"""Practical drill catalog shared by Flask and the static GitHub Pages build."""

SPECS = [
    ("inside-foot-gates", "Inside-Foot Gate Passing", "Passing", "Beginner", 8, "1 ball and 4 cones", "Accurate short passing through a target gate"),
    ("two-touch-wall-rhythm", "Two-Touch Wall Rhythm", "Passing", "Beginner", 8, "1 ball and a safe wall", "First touch away from pressure"),
    ("pass-and-follow", "Pass and Follow", "Passing", "Beginner", 10, "1 ball and 3 cones", "Passing then moving into the next lane"),
    ("triangle-passing", "Three-Player Triangle", "Passing", "Beginner", 10, "1 ball and 3 cones", "Angles, weight, and support"),
    ("bounce-pass-combination", "Bounce-Pass Combination", "Passing", "Intermediate", 10, "1 ball and a partner", "Third-player combination timing"),
    ("receive-turn-pass", "Receive, Turn, Pass", "Passing", "Intermediate", 12, "1 ball, partner, and 4 cones", "Open body and play forward"),
    ("long-pass-targets", "Long-Pass Target Gates", "Passing", "Intermediate", 12, "1 ball and 4 cones", "Driven passing over distance"),
    ("moving-wall-pass", "Moving Wall Pass", "Passing", "Intermediate", 10, "1 ball and a partner", "Pass into a teammate's path"),
    ("third-man-pattern", "Third-Man Pattern", "Passing", "Advanced", 14, "1 ball, 3 players, and 4 cones", "Timing a third-player run"),
    ("pressure-pass-box", "Pressure Pass Box", "Passing", "Advanced", 12, "1 ball, 4 cones, and a defender", "Fast decisions under light pressure"),
    ("inside-outside-touch", "Inside-Outside Touches", "Dribbling", "Beginner", 8, "1 ball and 2 cones", "Soft touches with both sides of each foot"),
    ("sole-roll-foundation", "Sole Roll Foundation", "Dribbling", "Beginner", 8, "1 ball and 2 cones", "Control and balance with the sole"),
    ("figure-eight-dribble", "Figure-Eight Dribble", "Dribbling", "Beginner", 8, "1 ball and 2 cones", "Close control around two markers"),
    ("stop-start-dribble", "Stop-Start Dribble", "Dribbling", "Beginner", 8, "1 ball and 4 cones", "Changing speed without losing control"),
    ("four-corner-carry", "Four-Corner Carry", "Dribbling", "Beginner", 10, "1 ball and 4 cones", "Carrying the ball into open space"),
    ("inside-cut-escape", "Inside-Cut Escape", "Dribbling", "Intermediate", 10, "1 ball and 4 cones", "Cutting away from a recovering defender"),
    ("outside-cut-escape", "Outside-Cut Escape", "Dribbling", "Intermediate", 10, "1 ball and 4 cones", "Protecting the ball through a turn"),
    ("scissors-and-go", "Scissors and Go", "Dribbling", "Intermediate", 10, "1 ball and 3 cones", "Selling a fake before accelerating"),
    ("drag-back-turn", "Drag-Back Turn", "Dribbling", "Beginner", 8, "1 ball and 3 cones", "Stopping and reversing under control"),
    ("sole-roll-turn", "Sole-Roll Turn", "Dribbling", "Intermediate", 10, "1 ball and 3 cones", "Rolling across the body and escaping"),
    ("weak-foot-slalom", "Weak-Foot Slalom", "Dribbling", "Beginner", 10, "1 ball and 6 cones", "Building confidence with the weaker foot"),
    ("head-up-dribble", "Head-Up Dribble Scan", "Dribbling", "Beginner", 8, "1 ball and 4 cones", "Scanning while carrying the ball"),
    ("gate-change-race", "Gate Change Race", "Dribbling", "Intermediate", 12, "1 ball and 6 cones", "Choosing a gate and changing direction"),
    ("shield-and-spin", "Shield and Spin", "Dribbling", "Advanced", 12, "1 ball, partner, and 2 cones", "Using the body to protect and turn"),
    ("one-v-one-channel", "One-v-One Channel", "Dribbling", "Intermediate", 14, "1 ball, 2 cones, and a partner", "Beating a passive then live defender"),
    ("inside-foot-placement", "Inside-Foot Placement", "Finishing", "Beginner", 10, "1 ball, goal, and 2 cones", "Placing low finishes into corners"),
    ("laces-finishing", "Laces Finishing", "Finishing", "Beginner", 10, "1 ball, goal, and a partner", "Firm ankle and clean laces contact"),
    ("near-post-finishes", "Near-Post Finishes", "Finishing", "Intermediate", 12, "1 ball, goal, and a partner", "Finishing quickly before the angle closes"),
    ("far-post-finishes", "Far-Post Finishes", "Finishing", "Beginner", 12, "1 ball, goal, and a partner", "Opening the body to find the far corner"),
    ("cutback-finishing", "Cutback Finishing", "Finishing", "Intermediate", 12, "1 ball, goal, and a passer", "Arriving late for a controlled cutback"),
    ("rebound-finishing", "Rebound Finishing", "Finishing", "Beginner", 10, "1 ball, goal, and a partner", "Reacting to second balls"),
    ("finish-after-sprint", "Finish After Sprint", "Finishing", "Intermediate", 12, "1 ball, goal, and 3 cones", "Keeping technique after a short burst"),
    ("finish-after-turn", "Finish After Turn", "Finishing", "Intermediate", 12, "1 ball, goal, and a partner", "Turning away from pressure before shooting"),
    ("first-time-cross", "First-Time Cross Finish", "Finishing", "Advanced", 14, "1 ball, goal, and a wide passer", "Timing a run and finishing a cross"),
    ("volley-bounce", "Controlled Bounce Volley", "Finishing", "Advanced", 12, "1 ball, goal, and a partner", "Keeping a volley down from a bounce"),
    ("low-driven-finish", "Low-Driven Finishing", "Finishing", "Intermediate", 10, "1 ball, goal, and 2 cones", "Striking through the center of the ball"),
    ("finish-weak-foot-gate", "Weak-Foot Gate Finish", "Finishing", "Beginner", 10, "1 ball, goal, and 2 cones", "Selecting placement with the weaker foot"),
    ("angle-finishing", "Angle Finishing", "Finishing", "Beginner", 10, "1 ball, goal, and 3 cones", "Choosing a finish from a narrow angle"),
    ("second-touch-finish", "Second-Touch Finish", "Finishing", "Beginner", 10, "1 ball, goal, and a partner", "Setting the ball with one useful touch"),
    ("decision-finishing", "Two-Corner Decision Finish", "Finishing", "Intermediate", 12, "1 ball, goal, and a caller", "Seeing the target before striking"),
    ("scan-before-receive", "Scan Before Receive", "Game IQ", "Beginner", 6, "1 ball and a partner", "Checking both shoulders before the pass"),
    ("check-away-check-back", "Check Away, Check Back", "Game IQ", "Beginner", 8, "1 ball, partner, and 2 cones", "Creating separation before receiving"),
    ("third-player-movement", "Third-Player Movement", "Game IQ", "Intermediate", 10, "1 ball, 3 players, and 3 cones", "Moving after releasing the ball"),
    ("defensive-cover-shadow", "Cover Shadow Movement", "Game IQ", "Intermediate", 10, "1 ball, partner, and 4 cones", "Blocking a passing lane while closing"),
    ("press-or-drop", "Press or Drop Decision", "Game IQ", "Intermediate", 10, "2 players and 4 cones", "Recognizing when to step or protect space"),
    ("receive-on-back-foot", "Back-Foot Decision", "Game IQ", "Beginner", 8, "1 ball, partner, and 2 gates", "Receiving into the best next option"),
    ("color-call-reaction", "Color-Call Reaction", "Game IQ", "Beginner", 8, "1 ball, 4 cones, and a caller", "Reacting to information while moving"),
    ("support-angle-check", "Support Angle Check", "Game IQ", "Intermediate", 10, "1 ball, partner, and 3 cones", "Offering a useful angle after a pass"),
    ("small-sided-four-goal", "Four-Goal Decision Game", "Game IQ", "Advanced", 16, "1 ball, 4 cones, and 3-5 players", "Scanning and switching the point of attack"),
    ("two-zone-transition", "Two-Zone Transition", "Game IQ", "Advanced", 16, "1 ball, cones, and 4-6 players", "Recognizing the moment to attack or recover"),
]

_POINTS = {
    "Passing": ["Plant beside the ball", "Use the inside of the foot", "Pass to the correct foot", "Move after every pass"],
    "Dribbling": ["Keep the ball within playing distance", "Bend your knees", "Change speed after the move", "Use both feet"],
    "Finishing": ["Pick the target before contact", "Keep the ankle firm", "Stay balanced through the strike", "Reset after every attempt"],
    "Game IQ": ["Scan before the action", "Use the information you see", "Communicate clearly", "Move again after the decision"],
}
_MISTAKES = {
    "Passing": ["Standing still after passing", "Using too much force", "Receiving square to the field"],
    "Dribbling": ["Taking touches too far ahead", "Changing direction without slowing", "Looking down for the whole run"],
    "Finishing": ["Leaning back", "Swinging harder instead of placing", "Taking extra touches"],
    "Game IQ": ["Watching only the ball", "Scanning without changing position", "Making the same decision every time"],
}


def build_expansion():
    drills = {}
    for slug, name, category, difficulty, minutes, equipment, focus in SPECS:
        if category == "Passing":
            steps = [
                "Set up the cones in a clear passing lane and start with the ball at your feet.",
                "Complete 5 slow practice repetitions so the distance and pass weight feel comfortable.",
                "Work for 3 rounds of 60 seconds, passing with the correct foot and moving to the next angle after each pass.",
                "Rest 30 seconds between rounds, then switch feet or add the partner or defender for the final round.",
            ]
        elif category == "Dribbling":
            steps = [
                "Place the cones four to six yards apart on a flat surface and start with the ball under control.",
                "Walk through the pattern twice, using the exact touch or turn named in the drill.",
                "Complete 4 runs at a controlled pace, then 4 runs with a short acceleration after each move.",
                "Rest 30 seconds between runs and switch feet so the weaker side gets equal work.",
            ]
        elif category == "Finishing":
            steps = [
                "Place the ball six to eight yards from goal and mark a safe starting gate with cones.",
                "Do 3 unopposed practice finishes at half speed, focusing on balance and contact.",
                "Complete 3 sets of 5 finishes, retrieving the ball only after the shot and resetting quickly.",
                "Rest 45 seconds between sets, then change the starting side or finishing corner.",
            ]
        else:
            steps = [
                "Mark a small area with cones and agree on one clear cue, such as a color, call, or defender movement.",
                "Walk through 3 repetitions so everyone knows the starting position and next action.",
                "Complete 3 rounds of 60 seconds, making the decision before the ball arrives whenever possible.",
                "Rest 30 seconds between rounds and add speed or a passive defender only when the decisions stay accurate.",
            ]
        xp = 20 if difficulty == "Advanced" else 15 if difficulty == "Intermediate" else 10
        icon = {"Passing": "↔", "Dribbling": "↯", "Finishing": "◎", "Game IQ": "⌾"}[category]
        drills[slug] = {
            "name": name, "category": category, "difficulty": difficulty,
            "duration": f"{minutes} min", "xp": f"+{xp} XP", "icon": icon,
            "summary": f"A practical {minutes}-minute {category.lower()} session for {focus.lower()}.",
            "equipment": equipment, "focus": focus, "steps": steps,
            "points": _POINTS[category], "mistakes": _MISTAKES[category],
            "video_query": f"{name} soccer drill tutorial",
        }
    return drills


DRILL_EXPANSION = build_expansion()

import os
from modules.transcriber import transcribe_audio
from modules.analyzer import analyze_transcript
from modules.evaluate import extract_scores, calculate_final_score

AUDIO_FOLDER = "audio"


def main():

    if not os.path.exists(AUDIO_FOLDER):
        print("Audio folder not found")
        return

    files = os.listdir(AUDIO_FOLDER)

    audio_files = [f for f in files if f.lower().endswith((".wav", ".mp3", ".m4a"))]

    if not audio_files:
        print("No audio files found")
        return

    print(f"Found {len(audio_files)} file(s)")

    for file in audio_files:

        path = os.path.join(AUDIO_FOLDER, file)

        name = os.path.splitext(file)[0]

        print(f"\nProcessing: {file}")

        try:

            transcript = transcribe_audio(path)

            analysis = analyze_transcript(transcript)

            scores = extract_scores(analysis)

            final_score = calculate_final_score(scores)

            with open(f"{name}_transcript.txt", "w", encoding="utf-8") as f:
                f.write(transcript)

            with open(f"{name}_analysis.txt", "w", encoding="utf-8") as f:
                f.write(analysis)

            with open(f"{name}_scores.txt", "w", encoding="utf-8") as f:
                f.write(str(scores))
                f.write(f"\nFinal Score: {final_score}/100")

            print("Scores:", scores)
            print("Final Score:", final_score)

        except Exception as e:

            print("Error:", e)


if __name__ == "__main__":
    main()
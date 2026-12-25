---
name: study-a-video
description: Use when someone shares a video they like and wants theirs to work the same way. Measures its cuts, pace, words, sound and colour, then turns that into a plan.
---

# Study a video you like

Work from a file the person has the right to use. Copy the method. Never copy the words, artwork, characters, music or footage.

1. **Measure.** Do not trust your impression.
   - Length and size: `ffprobe -v error -show_entries format=duration:stream=width,height,r_frame_rate -of default=nw=1 video.mp4`
   - Cuts: `ffmpeg -hide_banner -i video.mp4 -vf "select='gt(scene,0.3)',showinfo" -an -f null -` and read each `pts_time`. Lower 0.3 if cuts are missing. Jump cuts inside one shot often stay hidden.
   - Loudness and pauses: `ffmpeg -hide_banner -i video.mp4 -af "silencedetect=n=-35dB:d=0.3,ebur128=framelog=quiet" -vn -f null -`. If the pauses are never silent, there is music or room sound.
   - Words with times, from a speech tool.
   - One picture for each shot, just after the cut.
2. **Fill this table,** one row for each shot: time, length, what is said, what is seen, what changed, why it is there.
3. **Find the pattern:**
   - What happens in the first two seconds, in picture and in words?
   - Which question opens, and when is it answered?
   - The middle shot length, and where it slows down on purpose.
   - Where text appears, how many words, for how long.
   - The two or three loudest moments, and the quiet just before them.
4. **Say what you know and what you guess.** You can see how it is made. You cannot see why it got views: the person, the topic, the timing and luck count too.
5. **Write a plan for their video:** the same jobs in the same order, with their own story, words and pictures.
6. **Compare after the first cut.** Measure the draft the same way and show both side by side: length, middle shot, first cut, pauses, brightness. Match the pace, and match colour only if the scenes are alike.

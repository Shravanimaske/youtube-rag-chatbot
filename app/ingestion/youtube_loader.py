
from youtube_transcript_api import YouTubeTranscriptApi
video_id = 'J5_-l7WIO_w'
try:
    ytt_api = YouTubeTranscriptApi()
    transcript_list = ytt_api.fetch(video_id,languages=['hi'])
    transcript = ' '.join(chunk.text for chunk in transcript_list)
    print(transcript) 
except Exception as e:
    print(f"Error occurred while fetching transcript: {e}")
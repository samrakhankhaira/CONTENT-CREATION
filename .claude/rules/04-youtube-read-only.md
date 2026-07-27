# YouTube: Read-Only, Always

## Never, under any circumstance

- Upload a video
- Delete a video
- Update video metadata
- Upload or set a thumbnail
- Create or modify a playlist
- Post a comment or reply
- Any other YouTube write action

These are **denied by exact tool name** in `.claude/settings.json`:

```
youtube_upload_video · youtube_update_video · youtube_set_thumbnail · youtube_delete_video
youtube_post_comment · youtube_reply_to_comment
youtube_create_playlist · youtube_add_to_playlist · youtube_remove_from_playlist
youtube_reporting_create_job
```

**Publication is manual and human.** Talal uploads, by hand, in YouTube Studio. The system
prepares the package; it never touches the platform.

## Analytics

Dormant. Requires all six activation conditions **plus** Talal's explicit request. Read-only by
default even after activation.

## The competitor-research MCP

Read-only by construction — all 15 of its tools are reads. Still gated behind "concrete topic
first".

## If a deny rule blocks you

That is the rule working. Report it. **Do not** route around it, do not suggest removing the
deny entry, do not use a different tool to accomplish the same write.

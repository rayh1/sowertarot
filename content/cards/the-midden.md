---
title: "The Midden"
concept: "Spent things returned become soil"
key_terms: ["midden", "compost", "humus", "decay", "rot"]
created: "2026-12-17"
seed: 171228
image_status: "present"
prompt_status: "original"
image: "card_the-midden.png"
clip: "the-midden_code_v1.mp4"
sown_by: "2026-12-17"
renders_tried: 24
---

# The Midden

*An original tarot card in the Rider-Waite tradition*

![The Midden](/media/card_the-midden.png)

## Visual Description

### Composition

A low, rounded heap of dark brown earth and rotting scraps stands in the middle of the card on a bare patch of ground between garden beds. A woman in a faded madder-red linen kirtle, a long white linen apron and a white linen coif stands at its left side, head bowed, and holds a wicker basket of green cabbage leaves low over its top, about to tip it out. A young leafy shoot grows out of the heap's side, a few leaves lie fallen at its foot, and two hens peck around its edge. Behind her rows of young green crops run back across the garden to a thatched whitewashed cottage, a dark tree stands on the left, and low blue hills lie under an even grey sky.

### Symbolism

The woman gives back what has been used up; the heap does the rest. Its top takes the fresh scraps while its body is already earth, so the heap is time made visible, from refuse to soil. The shoot growing unasked from its side is the fertility rot produces without being tended. The hens are the small hungers that live off what others discard. The rows of crops behind her are where the heap's soil will go: the Midden feeds the Sower's ground. The bowed head and the plain apron mark it as a household's work, done daily and without honour.

### Atmosphere

A mild, overcast morning without sun or moon, the light soft and even. Homely and unhurried, with the warm smell of turned earth implied. The palette is earthy: umber soil, red and white cloth, the fresh green of the shoot and the young rows.

## Archetypal Essence

The Midden is the heap behind the house where everything used up goes: bones, shells, ash, broken pots and peelings. Nobody honours it, yet it is where the cycle closes. What was taken from the land and spent is handed back, and in time the heap turns dark and soft and becomes the richest soil there is, the ground the next seed wants. The Midden is also a record: dig into it and you can read how people lived, layer by layer, by what they threw away. The card speaks of waste that is not wasted, of patient rot as a kind of making, and of the honesty of what we discard. It asks what you have cast aside, and what it could still feed if you let it break down.

## Render Prompt

```
A woman in a faded madder-red linen kirtle, a plain undyed linen apron tied at the waist and a white linen coif stands beside a low, wide, rounded mound of dark brown rotting kitchen scraps and earth and tips a wicker basket over it, so green cabbage leaves and carrot tops tumble onto its top. At the foot of the mound the oldest layers have turned to crumbly black soil, and a squash vine with broad green leaves and one yellow flower grows out of it. Two brown hens peck at the mound's edge. Behind her stand a thatched cottage with whitewashed wattle-and-daub walls and a wattle fence around garden beds with young green rows, and low hills lie under a soft, even, overcast grey-blue morning sky. Humble, homely, quietly fertile.
```

## Render Record

<details>
<summary>Seed 171228 · tarot_flux_final_01734_.png — full render recipe</summary>

Written by `place_card.py` with the image above. It holds everything needed to re-render that image without the ComfyUI output file — `render_card.py --from-card "<title>"` does all of it: post `workflow` to ComfyUI's `/prompt` endpoint, then run `frame_card.py --art <output> --title <title> <frame_flags>`; for each entry in `repairs`, first apply it to the unframed art: a Qwen edit runs its `workflow` and keeps the result only inside `box` (soft edge `feather`), then, if `tone_match` is true, evens the box's tone (`repair_tools.tone_match`), as `edit_card.py` does; a `method: fill_disc` entry fills the disc in `box` from the sky around it with its `grow`/`thresh` (`repair_tools.fill_disc`, no AI model); a `method: fill_halo` entry fills the light rim round the linework in `box` from the sky with its `grow` (`repair_tools.fill_halo`, no AI model). The model files named below must exist in ComfyUI.

- Rendered: 2026-12-17T15:56:49+01:00 · ComfyUI 0.48.0 · output `tarot_flux_final_01734_.png`
- Seed: 171228
- Models: `flux1-dev-fp8.safetensors`, `4x-UltraSharp.pth`, `sowtarot_woodcut-v1.safetensors` (LoRA, strength 1.0)
- Frame flags: `--art-crop 0.035 --paper 216,199,158 --ink 26,22,18 --margin-frac 0.020 --border-frac 0.008 --banner-frac 0.085`

```json
{
  "rendered": "2026-12-17T15:56:49+01:00",
  "comfyui_version": "0.48.0",
  "comfy_file": "tarot_flux_final_01734_.png",
  "seed": 171228,
  "title": "The Midden",
  "scene": "A woman in a faded madder-red linen kirtle, a plain undyed linen apron tied at the waist and a white linen coif stands beside a low, wide, rounded mound of dark brown rotting kitchen scraps and earth and tips a wicker basket over it, so green cabbage leaves and carrot tops tumble onto its top. At the foot of the mound the oldest layers have turned to crumbly black soil, and a squash vine with broad green leaves and one yellow flower grows out of it. Two brown hens peck at the mound's edge. Behind her stand a thatched cottage with whitewashed wattle-and-daub walls and a wattle fence around garden beds with young green rows, and low hills lie under a soft, even, overcast grey-blue morning sky. Humble, homely, quietly fertile.",
  "prompt": "wdctarot. A hand-drawn illustration in the style of Pamela Colman Smith and early-twentieth-century esoteric book-plate art, rendered as a bold woodcut / linocut print: heavy black ink outlines on every form, dense cross-hatching and hatched shading, high tonal contrast, strong graphic linework, flat screen-printed color fills, and an aged-paper grain. Muted earthy palette: slate blue-grey, ochre and umber, sage green, aged cream. Symbolic, archetypal, calm and reverent storybook mood. A single full-bleed scene that fills the whole image, flat 2D illustration, no photorealism, no 3D render, no modern objects.\n\nA woman in a faded madder-red linen kirtle, a plain undyed linen apron tied at the waist and a white linen coif stands beside a low, wide, rounded mound of dark brown rotting kitchen scraps and earth and tips a wicker basket over it, so green cabbage leaves and carrot tops tumble onto its top. At the foot of the mound the oldest layers have turned to crumbly black soil, and a squash vine with broad green leaves and one yellow flower grows out of it. Two brown hens peck at the mound's edge. Behind her stand a thatched cottage with whitewashed wattle-and-daub walls and a wattle fence around garden beds with young green rows, and low hills lie under a soft, even, overcast grey-blue morning sky. Humble, homely, quietly fertile.\n\nComposition fills the whole frame. No text, no lettering, no title, no border, no banner, no card frame, no signature, no page numbers.",
  "frame_flags": [
    "--art-crop",
    "0.035",
    "--paper",
    "216,199,158",
    "--ink",
    "26,22,18",
    "--margin-frac",
    "0.020",
    "--border-frac",
    "0.008",
    "--banner-frac",
    "0.085"
  ],
  "workflow": {
    "4445667083308169": {
      "inputs": {
        "ckpt_name": "flux1-dev-fp8.safetensors"
      },
      "class_type": "CheckpointLoaderSimple",
      "_meta": {
        "title": "Load Checkpoint"
      }
    },
    "3988400399187937": {
      "inputs": {
        "text": "wdctarot. A hand-drawn illustration in the style of Pamela Colman Smith and early-twentieth-century esoteric book-plate art, rendered as a bold woodcut / linocut print: heavy black ink outlines on every form, dense cross-hatching and hatched shading, high tonal contrast, strong graphic linework, flat screen-printed color fills, and an aged-paper grain. Muted earthy palette: slate blue-grey, ochre and umber, sage green, aged cream. Symbolic, archetypal, calm and reverent storybook mood. A single full-bleed scene that fills the whole image, flat 2D illustration, no photorealism, no 3D render, no modern objects.\n\nA woman in a faded madder-red linen kirtle, a plain undyed linen apron tied at the waist and a white linen coif stands beside a low, wide, rounded mound of dark brown rotting kitchen scraps and earth and tips a wicker basket over it, so green cabbage leaves and carrot tops tumble onto its top. At the foot of the mound the oldest layers have turned to crumbly black soil, and a squash vine with broad green leaves and one yellow flower grows out of it. Two brown hens peck at the mound's edge. Behind her stand a thatched cottage with whitewashed wattle-and-daub walls and a wattle fence around garden beds with young green rows, and low hills lie under a soft, even, overcast grey-blue morning sky. Humble, homely, quietly fertile.\n\nComposition fills the whole frame. No text, no lettering, no title, no border, no banner, no card frame, no signature, no page numbers.",
        "clip": [
          "2708406073710926",
          1
        ]
      },
      "class_type": "CLIPTextEncode",
      "_meta": {
        "title": "CLIP Text Encode (Prompt)"
      }
    },
    "3351178248307577": {
      "inputs": {
        "guidance": 3.5,
        "conditioning": [
          "3988400399187937",
          0
        ]
      },
      "class_type": "FluxGuidance",
      "_meta": {
        "title": "FluxGuidance"
      }
    },
    "3966392173087885": {
      "inputs": {
        "conditioning": [
          "3988400399187937",
          0
        ]
      },
      "class_type": "ConditioningZeroOut",
      "_meta": {
        "title": "Conditioning Zero Out"
      }
    },
    "2149758162015531": {
      "inputs": {
        "width": 896,
        "height": 1536,
        "batch_size": 1
      },
      "class_type": "EmptySD3LatentImage",
      "_meta": {
        "title": "EmptySD3LatentImage"
      }
    },
    "502708169065303": {
      "inputs": {
        "seed": 171228,
        "steps": 20,
        "cfg": 1.0,
        "sampler_name": "euler",
        "scheduler": "simple",
        "denoise": 1.0,
        "model": [
          "2708406073710926",
          0
        ],
        "positive": [
          "3351178248307577",
          0
        ],
        "negative": [
          "3966392173087885",
          0
        ],
        "latent_image": [
          "2149758162015531",
          0
        ]
      },
      "class_type": "KSampler",
      "_meta": {
        "title": "KSampler"
      }
    },
    "1617950119549939": {
      "inputs": {
        "samples": [
          "502708169065303",
          0
        ],
        "vae": [
          "4445667083308169",
          2
        ]
      },
      "class_type": "VAEDecode",
      "_meta": {
        "title": "VAE Decode"
      }
    },
    "3880964665895773": {
      "inputs": {
        "filename_prefix": "tarot_flux",
        "images": [
          "1617950119549939",
          0
        ]
      },
      "class_type": "SaveImage",
      "_meta": {
        "title": "Save Image"
      }
    },
    "1279432504611721": {
      "inputs": {
        "model_name": "4x-UltraSharp.pth"
      },
      "class_type": "UpscaleModelLoader",
      "_meta": {
        "title": "Load Upscale Model"
      }
    },
    "1107469044429072": {
      "inputs": {
        "upscale_model": [
          "1279432504611721",
          0
        ],
        "image": [
          "1617950119549939",
          0
        ]
      },
      "class_type": "ImageUpscaleWithModel",
      "_meta": {
        "title": "Upscale Image (using Model)"
      }
    },
    "2411597916599562": {
      "inputs": {
        "upscale_method": "nearest-exact",
        "width": 1024,
        "height": 1792,
        "crop": "center",
        "image": [
          "1107469044429072",
          0
        ]
      },
      "class_type": "ImageScale",
      "_meta": {
        "title": "Upscale Image"
      }
    },
    "3886908355529710": {
      "inputs": {
        "filename_prefix": "tarot_flux_final",
        "images": [
          "2411597916599562",
          0
        ]
      },
      "class_type": "SaveImage",
      "_meta": {
        "title": "Save Image"
      }
    },
    "2708406073710926": {
      "inputs": {
        "lora_name": "sowtarot_woodcut-v1.safetensors",
        "strength_model": 1.0,
        "strength_clip": 1.0,
        "model": [
          "4445667083308169",
          0
        ],
        "clip": [
          "4445667083308169",
          1
        ]
      },
      "class_type": "LoraLoader",
      "_meta": {
        "title": "Load LoRA (Model and CLIP)"
      }
    }
  }
}
```

</details>

import argparse
import sys
import cv2
from netra import Netra

def main():
    parser = argparse.ArgumentParser(description="Netra: Mata Digital untuk Pemrosesan Citra")
    parser.add_argument('--info', type=str, help="Get information about an image file")
    parser.add_argument('--resize', type=str, help="Resize an image file")
    parser.add_argument('--width', type=int, help="Target width for resize")
    parser.add_argument('--height', type=int, help="Target height for resize")
    parser.add_argument('--output', type=str, help="Output filename")
    parser.add_argument('--grayscale', type=str, help="Convert image to grayscale")
    parser.add_argument('--clean', type=str, help="Apply clean_image pipeline to an image")
    parser.add_argument('--rotate', type=str, help="Straighten image automatically")
    parser.add_argument('--sketch', type=str, help="Convert image to pencil sketch")
    parser.add_argument('--cartoon', type=str, help="Convert image to cartoon effect")
    parser.add_argument('--sepia', type=str, help="Apply sepia filter")
    parser.add_argument('--watermark', type=str, help="Text to add as watermark")
    parser.add_argument('--input', type=str, help="Input image for watermark")

    args = parser.parse_args()

    if args.info:
        img = Netra.load(args.info)
        if img is not None:
            info = Netra.get_info(img)
            print(f"Image Information for '{args.info}':")
            for k, v in info.items():
                print(f"  {k.capitalize()}: {v}")
        else:
            print(f"Error: Could not load image '{args.info}'")

    elif args.resize:
        img = Netra.load(args.resize)
        if img is not None:
            result = Netra.smart_resize(img, width=args.width, height=args.height)
            out_file = args.output if args.output else "resized_output.jpg"
            Netra.save(out_file, result)
            print(f"Image resized and saved to '{out_file}'")
        else:
            print(f"Error: Could not load image '{args.resize}'")

    elif args.grayscale:
        img = Netra.load(args.grayscale)
        if img is not None:
            result = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            out_file = args.output if args.output else "grayscale_output.jpg"
            Netra.save(out_file, result)
            print(f"Image converted to grayscale and saved to '{out_file}'")
            
    elif args.clean:
        img = Netra.load(args.clean)
        if img is not None:
            result = Netra.clean_image(img)
            out_file = args.output if args.output else "cleaned_output.jpg"
            Netra.save(out_file, result)
            print(f"Image cleaned and saved to '{out_file}'")

    elif args.rotate:
        img = Netra.load(args.rotate)
        if img is not None:
            result = Netra.auto_rotate(img)
            out_file = args.output if args.output else "rotated_output.jpg"
            Netra.save(out_file, result)
            print(f"Image straightened and saved to '{out_file}'")

    elif args.sketch:
        img = Netra.load(args.sketch)
        if img is not None:
            result = Netra.to_sketch(img)
            out_file = args.output if args.output else "sketch_output.jpg"
            Netra.save(out_file, result)
            print(f"Pencil sketch saved to '{out_file}'")

    elif args.cartoon:
        img = Netra.load(args.cartoon)
        if img is not None:
            result = Netra.to_cartoon(img)
            out_file = args.output if args.output else "cartoon_output.jpg"
            Netra.save(out_file, result)
            print(f"Cartoon effect saved to '{out_file}'")

    elif args.sepia:
        img = Netra.load(args.sepia)
        if img is not None:
            result = Netra.to_sepia(img)
            out_file = args.output if args.output else "sepia_output.jpg"
            Netra.save(out_file, result)
            print(f"Sepia filter applied and saved to '{out_file}'")

    elif args.watermark:
        if args.input:
            img = Netra.load(args.input)
            if img is not None:
                result = Netra.watermark(img, args.watermark)
                out_file = args.output if args.output else "watermarked_output.jpg"
                Netra.save(out_file, result)
                print(f"Watermarked image saved to '{out_file}'")
        else:
            print("Error: --input is required for --watermark")

    else:
        parser.print_help()

if __name__ == '__main__':
    main()

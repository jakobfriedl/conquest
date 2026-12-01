#
# Simple Reflective DLL build spec
#

x86:
	# load our x86 .o file AND turn it into position-independent code
	load "bin/loader.x86.o"
		# +gofirst moves go() to position 0 of our PIC
		make pic +gofirst +optimize +disco

		# OPT into x86 program fixes to allow data references without code hacks
		fixptrs "_caller"

		# OPT into PIC dynamic function resolution
		dfr "_resolve" "ror13"

		# merge the Tradecraft Garden Library into our PIC
		mergelib "../../libtcg.x86.zip"

		generate $KEY 128  # generate a random 128-byte key and assign it to the $KEY variable

		push $DLL
			xor $KEY    # xor the dll with the key
			preplen     # prepend its length
			link "dll"  # link it to the "dll" section

		push $KEY
			preplen      # prepend the key's length
			link "mask"  # link it to the "mask" section
			
		# we're done, export the final blob
		export

x64:
	load "bin/loader.x64.o"
		make pic +gofirst +optimize +disco

		dfr "resolve" "ror13"
		mergelib "../../libtcg.x64.zip"

		generate $KEY 128  # generate a random 128-byte key and assign it to the $KEY variable
		
		push $DLL
			xor $KEY    # xor the dll with the key
			preplen     # prepend its length
			link "dll"  # link it to the "dll" section

		push $KEY
			preplen      # prepend the key's length
			link "mask"  # link it to the "mask" section

		export

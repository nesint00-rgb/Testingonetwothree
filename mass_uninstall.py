#!/usr/bin/env python3
"""Mass uninstaller - removes pre-selected apps."""

import subprocess

apps_to_remove = [
    # Privacy/Bloatware
    ("com.free.vpn.super.hotspot.open", "Free VPN (data harvesting)"),
    ("con.hotspot.vpn.free.master", "Free VPN (data harvesting)"),
    ("de.mobileconcepts.cyberghost", "CyberGhost (redundant VPN)"),
    ("com.ironsrc.aura.appmanager.tmo", "T-Mobile bloatware"),
    ("com.google.android.apps.photosgo", "Gallery Go (duplicate)"),
    ("com.txtr.android.mmm", "Old ebook reader"),
    ("com.particlenews.newsbreak", "NewsBreak (data harvesting)"),
    ("com.unrollme", "Unroll.Me (sells email data)"),
    ("com.intsig.camscanner", "CamScanner (duplicate + malware history)"),
    # Casual/Ad-heavy Games
    ("com.scopely.monopolygo", "Monopoly Go"),
    ("com.king.candycrushsaga", "Candy Crush"),
    ("com.tripledot.solitaire", "Solitaire"),
    ("com.block.juggle", "Block Juggle"),
    ("com.hypercarrot.giantrush", "Giant Rush"),
    ("io.voodoo.holeio", "Hole.io"),
    ("io.voodoo.paper2", "Paper.io 2"),
    # Games - user selected
    ("com.PalmCourt.Wavelength", "Wavelength"),
    ("com.Polyculture.Prune", "Prune"),
    ("com.azurinteractive.pinball", "Pinball"),
    ("com.baldricksoft.moonshades_dungeon_crawler", "Moonshades"),
    ("com.bewgames.pirate", "Pirate game"),
    ("com.bountyofone.premium.mobile.gp", "Bounty of One"),
    ("com.circular.pixels", "Circular Pixels"),
    ("com.colobolo.chainball", "Chainball"),
    ("com.doghowlgames.thronefall", "Thronefall"),
    ("com.earlymorningstudio.vendirplagueoflies", "Vendir: Plague of Lies"),
    ("com.epicgames.portal", "Epic Games Store"),
    ("com.greencod.pinballdeluxereloaded", "Pinball Deluxe Reloaded"),
    ("com.heartbit.nerdsurvivors", "Nerd Survivors"),
    ("com.hemispheregames.osmos", "Osmos"),
    ("com.hwqgrhhjfd.idlefastfood", "Idle Fast Food"),
    ("com.kooapps.mylittletown", "My Little Town"),
    ("com.ndemiccreations.rebelinc", "Rebel Inc."),
    ("com.playdigious.northgard", "Northgard"),
    ("com.playmotional.cafe", "Cafe game"),
    ("com.steelcrategames.keeptalkingandnobodyexplodes", "Keep Talking"),
    ("com.strayfawnstudio.dungeonclawlermobile", "Dungeon Clawler"),
    ("com.supercell.hayday", "Hay Day"),
    ("com.the10tons.dysmantle", "DYSMANTLE"),
    ("com.torporgames.suzerain", "Suzerain"),
    ("com.trampolinetales.lbal", "LBAL"),
    ("com.trashboxbobylev.experiencedpixeldungeon.redone", "Pixel Dungeon"),
    ("com.yodo1.crossyroad", "Crossy Road"),
    ("dawsn.idlemmo", "Idle MMO"),
    ("fun.neal.infinite.craft", "Infinite Craft"),
    ("games.paveldogreat.fluidsim", "Fluid Sim"),
    ("hb.doom_and_destiny", "Doom and Destiny"),
    ("net.kairosoft.android.dorayaki", "Kairosoft game"),
    ("nz.co.codepoint.minimetro", "Mini Metro"),
    ("uk.co.powdertoy.tpt", "The Powder Toy"),
    # Redundant utilities
    ("com.hitrolab.audioeditor", "Audio editor"),
    ("com.iudesk.android.photo.editor", "Photo editor (have others)"),
    ("com.rhmsoft.edit.pro", "QuickEdit Pro"),
    ("com.github.ericytsang.screenfilter.app.android", "Screen filter"),
    ("com.fujifilm.instaxLinkWide", "Instax printer"),
    ("com.luxdelux.frequencygenerator", "Frequency generator"),
    ("lauresprojects.com.mictest", "Mic test"),
    ("com.useless.counter", "Useless counter"),
    ("com.mnt.apps.clickspeedtest", "Click speed test"),
    ("com.oceanwing.battery.cam", "Battery cam"),
    ("com.generalmills.btfe", "Box Tops for Education"),
    ("com.refind.android", "Refind"),
    # Mystery apps - user selected
    ("com.tenic.tenic", "Mannic (Morse code)"),
    ("com.senri.da", "Devil's Attorney"),
    ("com.lmsa.lmsaappclient", "LMSA"),
    ("com.pid.tbrab", "Turnip Boy Robs a Bank"),
]

def uninstall_app(package):
    """Try to uninstall an app."""
    result = subprocess.run(
        f"pm uninstall {package} 2>/dev/null",
        shell=True, capture_output=True, text=True
    )
    if "Success" in result.stdout:
        return True, "Uninstalled"

    result = subprocess.run(
        f"pm uninstall -k --user 0 {package} 2>/dev/null",
        shell=True, capture_output=True, text=True
    )
    if "Success" in result.stdout:
        return True, "Removed for current user"

    return False, result.stdout.strip() or result.stderr.strip() or "Failed"

def main():
    print("=" * 55)
    print("  MASS UNINSTALLER - 66 apps selected for removal")
    print("=" * 55)
    print()

    # Show the list
    for i, (pkg, name) in enumerate(apps_to_remove, 1):
        print(f"  {i:2d}. {name}")
        print(f"      {pkg}")

    print()
    print(f"Total: {len(apps_to_remove)} apps")
    print()

    confirm = input("Type 'yes' to uninstall all, or 'q' to quit: ").strip().lower()
    if confirm != 'yes':
        print("Cancelled.")
        return

    print()
    success = 0
    failed = 0
    removed_user = 0

    for i, (pkg, name) in enumerate(apps_to_remove, 1):
        print(f"[{i}/{len(apps_to_remove)}] {name}... ", end="", flush=True)
        ok, msg = uninstall_app(pkg)
        if ok:
            if "current user" in msg:
                print(f"OK (hidden)")
                removed_user += 1
            else:
                print(f"OK (removed)")
            success += 1
        else:
            print(f"SKIP ({msg})")
            failed += 1

    print()
    print("=" * 55)
    print(f"  Done!")
    print(f"  Fully uninstalled: {success - removed_user}")
    print(f"  Hidden (user-level): {removed_user}")
    print(f"  Failed/skipped: {failed}")
    print("=" * 55)
    print()
    print("Some apps may need a reboot to fully disappear.")

if __name__ == "__main__":
    main()

Brain connects as a Freebox app, with no password to type:

1. Brain has to reach the Freebox on the local network. Keep the address `http://mafreebox.freebox.fr`, or type the box's own, often `http://192.168.1.254`.
2. Stand by the Freebox Server: right after installing, Brain asks for authorization and its screen shows the request from **Brain assistant**.
3. Confirm it with the box's arrows. Brain's window updates by itself.
4. For the assistant to change the box (port forwards, DHCP leases, device names, Wi-Fi, reboot), give **Brain assistant** the **Modification des réglages de la Freebox** permission in Freebox OS's access management, on the apps tab. Without it those calls are refused with `insufficient_rights`, and reads still work.
5. The call log also needs the calls permission, in the same list.

Each call has a risk. In **Auto jusqu'à faible** mode the assistant reads, reserves an address, renames or wakes a device without asking. **Auto jusqu'à moyen** adds port forwards and removing a reservation. Turning the Wi-Fi off and rebooting the box are always asked, except in **Automatique** mode.

To revoke access later, remove **Brain assistant** from the same list.
